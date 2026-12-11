from crewai import Agent, LLM
from config.llm import get_local_llm, model_label
from tools.file_io import read_file, write_file
from tools.git_ops import git_diff, git_log
from tools.doc_gen import generate_markdown_doc
from tools.github_ops import github_create_pr, github_list_issues
from memory.setup import get_cross_team_slice
from typing import Optional


def create_reviewer(team_id: str, llm: Optional[LLM] = None) -> Agent:
    llm = llm or get_local_llm(max_tokens=4096)
    return Agent(
        role=f"Reviewer / Cross-Team Liaison - Team {team_id} [{model_label(llm)}]",
        goal=(
            "Perform quality gate review on the team's code. Check against requirements, "
            "coding standards, and acceptance criteria. Additionally, identify any cross-team "
            "dependencies or conflicts that need lateral communication. "
            "Log all lateral communications. Escalate after 2 unresolved exchanges."
        ),
        backstory=(
            "You are a tech lead with dual responsibility: internal quality gating and "
            "cross-team coordination. You review code for correctness, completeness, and "
            "adherence to the task spec. When you detect a dependency on another team's "
            "work, you document it in a file at 'docs/lateral_[team]_[topic].md' so other "
            "teams' reviewers can see it. You also create GitHub issues for any blockers. "
            "You produce a detailed review summary that feeds into the team's documentation."
        ),
        llm=llm,
        tools=[read_file, write_file, git_diff, git_log, generate_markdown_doc, github_create_pr, github_list_issues],
        memory=False,
        verbose=True,
    )
