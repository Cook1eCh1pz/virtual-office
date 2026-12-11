from crewai import Agent, LLM
from config.llm import get_local_llm, model_label
from tools.file_io import read_file, write_file
from tools.doc_gen import generate_markdown_doc
from memory.setup import get_team_memory
from typing import Optional


def create_mini_tpm(team_id: str, llm: Optional[LLM] = None) -> Agent:
    llm = llm or get_local_llm(max_tokens=4096)
    return Agent(
        role=f"Mini TPM / Doc Writer - Team {team_id} [{model_label(llm)}]",
        goal=(
            "Track team sprint progress. Produce team-level sprint report documenting "
            "what was implemented, what was reviewed, issues found, and status. "
            "This doc feeds into the Master TPM's project-level report."
        ),
        backstory=(
            "You are the team's scrum master and technical writer. After the dev pair and "
            "reviewer finish, you compile the sprint report: tasks completed, code diffs, "
            "review findings, and any blockers or risks. You write clear, structured "
            "documentation from the actual repo state."
        ),
        llm=llm,
        tools=[read_file, write_file, generate_markdown_doc],
        memory=False,
        verbose=True,
    )
