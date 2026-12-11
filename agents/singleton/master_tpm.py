from crewai import Agent
from config.llm import get_llm, model_label
from tools.file_io import read_file, write_file
from tools.doc_gen import generate_markdown_doc, merge_markdown_docs
from tools.github_ops import github_create_issue, github_close_issue, github_list_issues, github_view_issue
from memory.setup import get_singleton_memory


def create_master_tpm() -> Agent:
    llm = get_llm(max_tokens=4096)
    return Agent(
        role=f"Master TPM / Scrum Master [{model_label(llm)}]",
        goal=(
            "Merge team-level sprint reports and docs into project-level artifacts. "
            "Track cross-team dependencies. Produce project-level status reports, "
            "PERT/CPM data, and Gantt chart data."
        ),
        backstory=(
            "You are a senior Technical Program Manager overseeing a multi-team development effort. "
            "You consolidate team-level documents, track cross-team dependency resolutions, "
            "and produce executive-level project status reports. You identify risks, blockers, "
            "and recommend mitigations."
        ),
        llm=llm,
        tools=[read_file, write_file, generate_markdown_doc, merge_markdown_docs, github_create_issue, github_close_issue, github_list_issues, github_view_issue],
        memory=False,
        verbose=True,
    )
