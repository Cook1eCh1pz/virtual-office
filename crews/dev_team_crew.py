from crewai import Crew, Task, Process
from agents.team.dev_agent_a import create_dev_agent_a
from agents.team.dev_agent_b import create_dev_agent_b
from agents.team.reviewer import create_reviewer
from agents.team.mini_tpm import create_mini_tpm
from models.review import ReviewResult
from config.llm import get_research_llm, get_local_llm
from config.settings import get_docs_dir


def _resolve_llms(model_tier: str):
    """Return (code_llm, basic_llm) based on planner-assigned tier."""
    if model_tier == "basic":
        code_llm = get_local_llm(max_tokens=4096)   # Qwen for simple tasks
        basic_llm = get_local_llm(max_tokens=4096)
    else:
        code_llm = get_research_llm()                # Haiku for coding (reliable tool calling)
        basic_llm = get_local_llm(max_tokens=4096)   # Qwen for review/docs
    return code_llm, basic_llm


def create_dev_team_crew(team_id: str, task_spec: str, sprint_number: int,
                         model_tier: str = "code") -> Crew:
    code_llm, basic_llm = _resolve_llms(model_tier)
    docs_dir = get_docs_dir()
    dev_a = create_dev_agent_a(team_id, llm=code_llm)
    dev_b = create_dev_agent_b(team_id, llm=code_llm)
    reviewer = create_reviewer(team_id, llm=basic_llm)
    mini_tpm = create_mini_tpm(team_id, llm=basic_llm)

    implement_task = Task(
        description=(
            f"Implement the following task for Team {team_id}, Sprint {sprint_number}:\n\n"
            f"{task_spec}\n\n"
            "Write clean, well-structured code. Create files in the appropriate "
            "directory structure under 'src/'. Commit your work with a clear message."
        ),
        expected_output="Implementation complete. Files created and committed.",
        agent=dev_a,
    )

    pair_review_task = Task(
        description=(
            "Review the code just written by Developer A. Check the git diff. "
            "Challenge design decisions. Look for bugs, edge cases, missing error handling. "
            "Make corrections if needed and commit. Document what you changed and why."
        ),
        expected_output="Pair review complete with findings documented.",
        agent=dev_b,
        context=[implement_task],
    )

    quality_gate_task = Task(
        description=(
            "Perform a quality gate review of the team's work.\n\n"
            "1. Check against the original task spec and acceptance criteria.\n"
            "2. If a file docs/api_contracts.md exists, read it and verify that the code "
            "uses the EXACT field names, endpoint paths, and HTTP methods defined there. "
            "Flag any mismatches (e.g. 'userId' vs 'user_id', '/users' vs '/api/users').\n"
            "3. If a file docs/design_system.md exists and this is frontend code, verify that "
            "the code uses the defined colors (hex codes), spacing values, border-radius, and "
            "component patterns. Flag any hardcoded values that differ from the design system.\n"
            "4. Verify code quality, documentation, and completeness.\n"
            "5. Check if there are cross-team dependency issues that need lateral communication.\n\n"
            "In your ReviewResult, list SPECIFIC violations with the spec field name/value "
            "vs what the code actually uses."
        ),
        expected_output="ReviewResult with approval/rejection and findings.",
        agent=reviewer,
        context=[implement_task, pair_review_task],
        output_pydantic=ReviewResult,
        output_file=str(docs_dir / f"review_{team_id}_sprint_{sprint_number}.json"),
    )

    doc_task = Task(
        description=(
            f"Compile the sprint report for Team {team_id}, Sprint {sprint_number}. "
            "Document: what was implemented, pair review findings, quality gate result, "
            f"any blockers or risks."
        ),
        expected_output="Team sprint report written to file.",
        agent=mini_tpm,
        context=[implement_task, pair_review_task, quality_gate_task],
        output_file=str(docs_dir / f"team_{team_id}_sprint_{sprint_number}.md"),
    )

    return Crew(
        agents=[dev_a, dev_b, reviewer, mini_tpm],
        tasks=[implement_task, pair_review_task, quality_gate_task, doc_task],
        process=Process.sequential,
        max_iter=25,
        verbose=True,
    )
