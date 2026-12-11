from crewai import Agent
from config.llm import get_llm, model_label
from tools.file_io import read_file
from tools.doc_gen import generate_markdown_doc
from memory.setup import get_singleton_memory


def create_retro_agent() -> Agent:
    llm = get_llm(max_tokens=4096)
    return Agent(
        role=f"Retrospective and CPM Analyst [{model_label(llm)}]",
        goal=(
            "Analyze sprint performance: token usage, task completion rates, "
            "bottleneck identification, critical path analysis. Build a knowledge base "
            "of what works and what does not over successive sprints."
        ),
        backstory=(
            "You are a process improvement specialist with deep knowledge of CPM/PERT analysis. "
            "You compare estimated vs actual durations, identify the critical path, "
            "find workflow bottlenecks, and recommend concrete improvements for the next sprint. "
            "You track efficiency metrics and build institutional knowledge over time."
        ),
        llm=llm,
        tools=[read_file, generate_markdown_doc],
        memory=False,
        verbose=True,
    )
