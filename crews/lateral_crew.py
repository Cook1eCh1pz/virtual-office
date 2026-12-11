from crewai import Crew, Task, Process
from agents.team.reviewer import create_reviewer
from config.settings import MAX_LATERAL_EXCHANGES, get_docs_dir


def create_lateral_crew(from_team_id: str, to_team_id: str,
                        topic: str, message: str,
                        exchange_count: int) -> Crew:
    docs_dir = get_docs_dir()
    """Create a crew for reviewer-to-reviewer lateral communication."""
    from_reviewer = create_reviewer(from_team_id)
    to_reviewer = create_reviewer(to_team_id)

    respond_task = Task(
        description=(
            f"Lateral communication from Team {from_team_id} Reviewer to "
            f"Team {to_team_id} Reviewer.\n\n"
            f"Topic: {topic}\n"
            f"Message: {message}\n"
            f"Exchange #{exchange_count} of max {MAX_LATERAL_EXCHANGES}.\n\n"
            "Review the request from the other team's reviewer. "
            "Check your team's code and documentation to understand the dependency or conflict. "
            "Respond with either:\n"
            "1. A resolution - how to resolve the dependency/conflict\n"
            "2. An acknowledgment - what your team will change\n"
            "3. An escalation recommendation - if this needs Master TPM involvement\n\n"
            "Write your response to 'docs/lateral_{from_team}_{to_team}_exchange_{count}.md'."
        ),
        expected_output="Resolution, acknowledgment, or escalation recommendation.",
        agent=to_reviewer,
        output_file=str(docs_dir / f"lateral_{from_team_id}_{to_team_id}_exchange_{exchange_count}.md"),
    )

    return Crew(
        agents=[from_reviewer, to_reviewer],
        tasks=[respond_task],
        process=Process.sequential,
        verbose=True,
    )
