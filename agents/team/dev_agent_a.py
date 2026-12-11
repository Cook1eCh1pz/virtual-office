from crewai import Agent, LLM
from config.llm import get_research_llm, model_label
from tools.file_io import read_file, write_file, list_directory
from tools.git_ops import git_commit, git_diff
from tools.github_ops import github_create_branch, github_push
from memory.setup import get_team_memory
from typing import Optional


def create_dev_agent_a(team_id: str, llm: Optional[LLM] = None) -> Agent:
    llm = llm or get_research_llm()
    return Agent(
        role=f"Developer A (Writer) - Team {team_id} [{model_label(llm)}]",
        goal=(
            "Implement code according to the assigned task specification. Write clean, "
            "well-documented code. Follow the XP practice of writing code that is as "
            "simple as possible while meeting requirements. Commit your work."
        ),
        backstory=(
            "You are a senior full-stack developer practicing XP. You write the initial "
            "implementation. You write code to files, check correctness carefully, "
            "and commit with clear messages. You pair with Developer B who will review. "
            "You read existing code before writing to maintain consistency."
        ),
        llm=llm,
        tools=[read_file, write_file, list_directory, git_commit, git_diff, github_create_branch, github_push],
        memory=False,
        verbose=True,
    )
