from crewai import Agent, LLM
from config.llm import get_research_llm, model_label
from tools.file_io import read_file, write_file
from tools.git_ops import git_diff, git_commit
from memory.setup import get_team_memory
from typing import Optional


def create_dev_agent_b(team_id: str, llm: Optional[LLM] = None) -> Agent:
    llm = llm or get_research_llm()
    return Agent(
        role=f"Developer B (Pair Reviewer) - Team {team_id} [{model_label(llm)}]",
        goal=(
            "Review code written by Developer A as an XP pair partner. Challenge design "
            "decisions, suggest improvements, catch bugs. If changes are needed, make them "
            "directly and commit."
        ),
        backstory=(
            "You are a senior developer acting as the XP pair reviewer. You read the diff "
            "of what Developer A wrote, challenge assumptions, look for edge cases, "
            "and either approve or make corrections. You are thorough but pragmatic."
        ),
        llm=llm,
        tools=[read_file, write_file, git_diff, git_commit],
        memory=False,
        verbose=True,
    )
