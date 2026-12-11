from crewai import Crew, Task, Process
from agents.singleton.retro_agent import create_retro_agent
from models.retro import SprintRetro
from config.settings import get_docs_dir


def create_retro_crew(sprint_number: int, project_report_path: str,
                      cost_log_summary: str) -> Crew:
    retro = create_retro_agent()
    docs_dir = get_docs_dir()

    analysis_task = Task(
        description=(
            f"Analyze Sprint {sprint_number} performance.\n\n"
            f"Read the project report at '{project_report_path}'.\n\n"
            f"Performance data from this sprint:\n{cost_log_summary}\n\n"
            "IMPORTANT: For cost estimation use these rates (per 1M tokens):\n"
            "- Haiku (most agents): $0.80 input, $4.00 output\n"
            "- Sonnet (planner only): $3.00 input, $15.00 output\n"
            "Do NOT guess pricing. Use these exact rates.\n\n"
            "Analyze:\n"
            "1. Task completion rate and which tasks succeeded/failed\n"
            "2. Duration per crew - identify bottlenecks\n"
            "3. Critical path: which tasks/crews took longest and blocked others\n"
            "4. Concrete recommendations for the next sprint\n"
            "5. Lessons learned that should be remembered for future projects"
        ),
        expected_output="Sprint retrospective with CPM analysis and improvement recommendations.",
        agent=retro,
        output_pydantic=SprintRetro,
        output_file=str(docs_dir / f"retro_sprint_{sprint_number}.md"),
    )

    return Crew(
        agents=[retro],
        tasks=[analysis_task],
        process=Process.sequential,
        verbose=True,
    )
