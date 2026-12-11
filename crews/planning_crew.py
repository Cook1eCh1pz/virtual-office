from crewai import Crew, Task, Process
from agents.singleton.master_planner import create_master_planner
from config.settings import get_docs_dir


def create_planning_crew(requirements_json: str, effort: str = "full") -> Crew:
    docs_dir = get_docs_dir()
    docs_dir.mkdir(parents=True, exist_ok=True)
    plan_path = str(docs_dir / "project_plan.json")
    use_sonnet = (effort == "full")
    planner = create_master_planner(use_sonnet=use_sonnet)

    decompose_task = Task(
        description=(
            f"Read these requirements:\n\n{requirements_json}\n\n"
            "Decompose into epics, user stories, and tasks. Identify natural workstreams "
            "that can be developed in parallel. For each task, estimate hours and list dependencies. "
            "Use clear IDs like E1, S1.1, T1.1.1 for epics, stories, and tasks.\n\n"
            "IMPORTANT: The project MUST include a proper user interface. "
            "If the requirements specify a tech stack (e.g. React Native, Next.js, web app), "
            "plan the UI using that stack. Only if no UI framework is specified AND the project "
            "is a Python CLI tool, plan a terminal user interface (TUI) using 'rich' or 'textual'. "
            "The app must feel polished — no bare-bones CLI with just print statements."
        ),
        expected_output="Epics with stories and tasks, identified workstreams.",
        agent=planner,
    )

    topology_task = Task(
        description=(
            "Based on the decomposition, decide the team topology. "
            "Each team gets a set of epics that form a cohesive workstream. "
            "Minimize cross-team dependencies. For small projects use 1 team. "
            "For each team, assign a model_tier field: use 'code' for teams doing complex "
            "implementation (algorithms, data models, business logic, TUI, integrations) "
            "and 'basic' for teams doing lightweight work (config, docs, simple scripts, glue code). "
            "When in doubt, use 'code'. "
            "Produce a complete ProjectPlan. "
            "Write the plan to 'docs/project_plan.json'.\n\n"
            "IMPORTANT: Keep the plan CONCISE. Use short descriptions (1-2 sentences max per task). "
            "Limit to 4-6 epics with 2-4 stories each. Do NOT over-decompose. "
            "Each story should have 2-4 tasks, not more. Brevity is critical — "
            "the JSON must fit within token limits."
        ),
        expected_output=(
            "A complete ProjectPlan as valid JSON with this exact structure: "
            '{"epics": [...], "teams": [...], "sprint_count": N, "current_sprint": 1}. '
            "Each epic has: id, title, stories (list of {id, title, description, acceptance_criteria, tasks}). "
            "Each task has: id, title, description, estimated_hours, dependencies, priority. "
            "Each team has: team_id, team_name, epics (list of epic IDs), model_tier. "
            "Output ONLY valid JSON, no markdown fences, no explanation."
        ),
        agent=planner,
        context=[decompose_task],
        output_file=plan_path,
        output_pydantic=None,
        output_json=None,
    )

    return Crew(
        agents=[planner],
        tasks=[decompose_task, topology_task],
        process=Process.sequential,
        verbose=True,
    )
