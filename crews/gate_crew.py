from crewai import Crew, Task, Process
from agents.singleton.ba_agent import create_ba_agent
from models.gate import GateResult
from config.settings import get_docs_dir


def create_gate_crew(gate_name: str, sprint_number: int, progress_summary: str) -> Crew:
    ba = create_ba_agent()
    docs_dir = get_docs_dir()

    present_task = Task(
        description=(
            f"VERIFICATION GATE: {gate_name} (Sprint {sprint_number})\n\n"
            f"Present this progress summary to the user:\n\n{progress_summary}\n\n"
            "Ask the user:\n"
            "1. Do they approve the progress so far?\n"
            "2. Are there any change requests or corrections?\n"
            "3. Should development continue, be revised, or be halted?\n"
            "Also check if there were any previously noted change requests in memory "
            "and present those as well.\n"
            "Collect their feedback thoroughly."
        ),
        expected_output="User feedback on the verification gate.",
        agent=ba,
        human_input=True,
    )

    decision_task = Task(
        description=(
            "Based on the user's feedback, produce a GateResult. "
            "Classify the decision as approve, revise, or halt. "
            "Capture any change requests with priority and affected requirements."
        ),
        expected_output="A structured GateResult.",
        agent=ba,
        context=[present_task],
        output_pydantic=GateResult,
        output_file=str(docs_dir / f"gate_{gate_name}_sprint_{sprint_number}.json"),
    )

    return Crew(
        agents=[ba],
        tasks=[present_task, decision_task],
        process=Process.sequential,
        verbose=True,
    )
