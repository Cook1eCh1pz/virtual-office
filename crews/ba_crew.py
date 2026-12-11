from crewai import Crew, Task, Process
from agents.singleton.ba_agent import create_ba_agent
from models.requirements import RequirementsDoc
from config.settings import get_docs_dir


def create_ba_crew(project_idea: str) -> Crew:
    ba = create_ba_agent()
    docs_dir = get_docs_dir()
    docs_dir.mkdir(parents=True, exist_ok=True)

    elicit_task = Task(
        description=(
            f"The user has this project idea:\n\n{project_idea}\n\n"
            "Conduct a structured requirements elicitation conversation. "
            "Start with open-ended questions to understand scope and vision. "
            "Then narrow down with specific questions about features, constraints, "
            "users, and priorities. Mirror back your understanding and ask for confirmation. "
            "Flag assumptions and open questions. "
            "If the user references any URLs or documents, fetch and read them."
        ),
        expected_output="A complete, structured requirements conversation transcript.",
        agent=ba,
        human_input=True,
    )

    formalize_task = Task(
        description=(
            "Based on the elicitation conversation, produce a formal structured "
            "requirements document. Include functional requirements with acceptance criteria, "
            "non-functional requirements, assumptions, open questions, and tech constraints."
        ),
        expected_output="A structured RequirementsDoc in JSON format.",
        agent=ba,
        context=[elicit_task],
        output_pydantic=RequirementsDoc,
        output_file=str(docs_dir / "requirements.json"),
    )

    return Crew(
        agents=[ba],
        tasks=[elicit_task, formalize_task],
        process=Process.sequential,
        verbose=True,
    )
