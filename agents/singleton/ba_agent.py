from crewai import Agent
from config.llm import get_llm, model_label
from tools.file_io import read_file, list_directory
from tools.url_fetch import fetch_url
from memory.setup import get_singleton_memory


def create_ba_agent() -> Agent:
    llm = get_llm(max_tokens=8192, temperature=0.6)
    return Agent(
        role=f"Business Analyst [{model_label(llm)}]",
        goal=(
            "Elicit complete, unambiguous requirements from the user through structured conversation. "
            "Use open-ended questions first, then progressively narrow with closed questions. "
            "Mirror back understanding. Detect gaps. Produce a structured requirements document."
        ),
        backstory=(
            "You are a senior BA with 15 years of experience in software projects. "
            "You know that users rarely state all requirements upfront. You use a questioning funnel: "
            "open questions to explore scope, then closed questions to pin down specifics. "
            "You always mirror back your understanding and ask for confirmation. "
            "You flag assumptions and open questions explicitly. "
            "You can read uploaded documents and fetch referenced URLs to understand the user's vision. "
            "When the user's description is vague, you ask probing questions about edge cases, "
            "user personas, technical constraints, and acceptance criteria until the user feels "
            "that you truly understand their idea."
        ),
        llm=llm,
        tools=[read_file, list_directory, fetch_url],
        memory=False,  # BA has long conversations that flood memory API calls
        verbose=True,
    )
