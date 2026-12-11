import os
import sys
import subprocess
from pathlib import Path
from dotenv import load_dotenv
from config.settings import setup_project_dir, set_project_dir, get_output_dir, get_docs_dir, get_src_dir, PROJECTS_DIR
from flows.main_flow import VirtualOfficeFlow, load_state
from crewai import Task, Crew, Process


def init_workspace():
    """Initialize project directory structure and git repo."""
    output_dir = get_output_dir()
    get_docs_dir().mkdir(parents=True, exist_ok=True)
    get_src_dir().mkdir(parents=True, exist_ok=True)

    git_dir = output_dir / ".git"
    if not git_dir.exists():
        subprocess.run(["git", "init", "-b", "main"], cwd=str(output_dir), capture_output=True)
        subprocess.run(["git", "config", "user.email", "virtualoffice@ai.local"],
                       cwd=str(output_dir), capture_output=True)
        subprocess.run(["git", "config", "user.name", "Virtual Office"],
                       cwd=str(output_dir), capture_output=True)
        subprocess.run(["git", "commit", "--allow-empty", "-m", "chore: initial commit"],
                       cwd=str(output_dir), capture_output=True)
        print(f"[Virtual Office] Initialized git repo at {output_dir}")


def create_github_repo(project_name: str, project_idea: str):
    """Create a private GitHub repo and push the initial commit."""
    output_dir = get_output_dir()
    repo_name = f"vo-{project_name}"
    # Use a placeholder; we'll update with a proper description after BA runs
    description = "Virtual Office project - description pending"

    print(f"[Virtual Office] Creating GitHub repo: {repo_name}")
    result = subprocess.run(
        ["gh", "repo", "create", repo_name,
         "--private",
         "--description", description,
         "--source", ".",
         "--push"],
        cwd=str(output_dir),
        capture_output=True,
        text=True,
        timeout=60,
    )
    if result.returncode == 0:
        print(f"[Virtual Office] GitHub repo created and pushed: {repo_name}")
    else:
        print(f"[Virtual Office] GitHub repo creation failed (continuing anyway): {result.stderr.strip()}")


def update_github_description(project_name: str, description: str):
    """Update the GitHub repo's about/description after requirements are known."""
    repo_name = f"vo-{project_name}"
    # Truncate to GitHub's 350 char limit
    desc = description[:350].strip()
    subprocess.run(
        ["gh", "repo", "edit", repo_name, "--description", desc],
        capture_output=True,
        text=True,
        timeout=30,
    )


def validate_env():
    """Check required environment variables."""
    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if not api_key or api_key == "your-api-key-here":
        print("ERROR: ANTHROPIC_API_KEY not set.")
        print("  1. Get your API key from https://console.anthropic.com")
        print("  2. Add it to .env: ANTHROPIC_API_KEY=sk-ant-...")
        sys.exit(1)


def list_existing_projects() -> list[Path]:
    """Find projects that have a saved state file."""
    if not PROJECTS_DIR.exists():
        return []
    projects = []
    for d in sorted(PROJECTS_DIR.iterdir()):
        if d.is_dir() and (d / "vo_state.json").exists():
            projects.append(d)
    return projects


def continue_project():
    """Show resumable projects and resume the selected one."""
    projects = list_existing_projects()
    if not projects:
        print("\nNo resumable projects found.")
        return

    print("\nResumable projects:")
    print("-" * 60)
    for i, p in enumerate(projects, 1):
        state = load_state(p)
        status = "COMPLETED" if state.completed else f"sprint {state.current_sprint}/{state.max_sprints}"
        print(f"  [{i}] {p.name}  ({status})")
        print(f"      {state.project_idea[:70]}")
    print()

    choice = input("Select project number (or 'b' to go back): ").strip()
    if choice.lower() == 'b' or not choice.isdigit():
        return
    idx = int(choice) - 1
    if idx < 0 or idx >= len(projects):
        print("Invalid selection.")
        return

    project_dir = projects[idx]
    set_project_dir(project_dir)
    state = load_state(project_dir)

    if state.completed:
        print(f"\n[Virtual Office] Project already completed. Opening chat...")
        project_name = project_dir.name
        _run_chat_session(project_name, state.project_idea)
        return

    print(f"\n[Virtual Office] Resuming: {project_dir.name}")
    flow = VirtualOfficeFlow()
    flow.resume_from_sprint(state)

    print(f"\n{'=' * 60}")
    print("  Virtual Office session complete.")
    print(f"  Project folder: {project_dir}")
    print(f"{'=' * 60}")
    _run_chat_session(project_dir.name, state.project_idea)


def main():
    load_dotenv()
    validate_env()

    if len(sys.argv) > 1:
        idea = " ".join(sys.argv[1:])
    else:
        print("=" * 60)
        print("  Virtual Office - AI Development Team")
        print("=" * 60)
        print()
        print("  [N] New project")
        print("  [C] Continue existing project")
        print()
        choice = input("Choose an option: ").strip().lower()

        if choice.startswith("c"):
            continue_project()
            return

        idea = input("\nDescribe your project idea: ")

    # Set up named project directory
    project_dir = setup_project_dir(idea)
    project_name = project_dir.name
    print(f"\n[Virtual Office] Project directory: {project_dir}")
    print(f"[Virtual Office] Starting: {idea[:100]}{'...' if len(idea) > 100 else ''}\n")

    init_workspace()
    create_github_repo(project_name, idea)

    flow = VirtualOfficeFlow()
    flow.state.project_idea = idea
    result = flow.kickoff()

    # Update GitHub repo description with proper summary from BA
    if flow.state.requirements and flow.state.requirements.summary:
        update_github_description(project_name, flow.state.requirements.summary)

    print(f"\n{'=' * 60}")
    print("  Virtual Office session complete.")
    print(f"  Project folder: {project_dir}")
    print(f"{'=' * 60}")

    # Post-project chat
    _run_chat_session(project_name, idea)


def _run_chat_session(project_name: str, project_idea: str):
    """Interactive Q&A loop about the finished project."""
    from agents.singleton.chat_agent import create_chat_agent

    print(f"\n{'=' * 60}")
    print("  Project Chat  —  ask anything about what was built.")
    print("  Type 'exit' or press Ctrl+C to quit.")
    print(f"{'=' * 60}\n")

    agent = create_chat_agent(project_name)

    while True:
        try:
            question = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n[Virtual Office] Chat ended.")
            break

        if not question:
            continue
        if question.lower() in ("exit", "quit", "bye"):
            print("[Virtual Office] Chat ended. Goodbye!")
            break

        task = Task(
            description=(
                f"Project: {project_name}\n"
                f"Original idea: {project_idea}\n\n"
                f"User question: {question}\n\n"
                f"The project files are in: {get_output_dir()}\n"
                "Read the relevant files (src/, docs/, README.md) and answer the user's question."
            ),
            expected_output="A clear, direct answer to the user's question.",
            agent=agent,
        )
        crew = Crew(agents=[agent], tasks=[task], process=Process.sequential, verbose=False)
        try:
            result = crew.kickoff()
            print(f"\nAssistant: {result.raw}\n")
        except Exception as e:
            print(f"\n[Chat error] {e}\n")


if __name__ == "__main__":
    main()
