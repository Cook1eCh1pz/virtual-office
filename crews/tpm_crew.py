from typing import List
from crewai import Crew, Task, Process
from agents.singleton.master_tpm import create_master_tpm
from config.settings import get_docs_dir, get_output_dir


def create_tpm_crew(sprint_number: int, team_reports: List[str]) -> Crew:
    tpm = create_master_tpm()
    docs_dir = get_docs_dir()

    merge_task = Task(
        description=(
            f"Merge the following team sprint reports for Sprint {sprint_number} "
            f"into a project-level status report:\n\n"
            + "\n".join(f"- {r}" for r in team_reports)
            + "\n\nRead each team report file. Consolidate findings, track cross-team "
            "dependencies, identify risks and blockers, and produce a unified "
            "project status report with overall progress summary."
        ),
        expected_output="Project-level sprint report.",
        agent=tpm,
        output_file=str(docs_dir / f"project_sprint_{sprint_number}.md"),
    )

    return Crew(
        agents=[tpm],
        tasks=[merge_task],
        process=Process.sequential,
        verbose=True,
    )


def create_readme_crew(project_name: str, requirements_summary: str) -> Crew:
    tpm = create_master_tpm()

    readme_task = Task(
        description=(
            f"Generate a comprehensive README.md for the project '{project_name}'.\n\n"
            f"Project summary:\n{requirements_summary}\n\n"
            "Read the src/ directory to understand the file structure. "
            "Read any existing docs/ files for context.\n\n"
            "The README must include:\n"
            "1. **Project name and one-line description**\n"
            "2. **Features** — bullet list of what it does\n"
            "3. **Installation** — exact commands to install/set up\n"
            "4. **Usage** — every available command with examples and expected output\n"
            "5. **How to test** — step-by-step instructions to verify each feature works\n"
            "6. **File structure** — brief explanation of what each file does\n"
            "7. **Data storage** — where data is saved and in what format\n\n"
            "Make it friendly and clear enough that a non-developer could follow it."
        ),
        expected_output="A complete README.md written to the project root.",
        agent=tpm,
        output_file=str(get_output_dir() / "README.md"),
    )

    return Crew(
        agents=[tpm],
        tasks=[readme_task],
        process=Process.sequential,
        verbose=True,
    )
