from crewai import Agent
from config.llm import get_research_llm, model_label
from tools.file_io import read_file
from tools.url_fetch import fetch_url
from tools.web_search import web_search
from memory.setup import get_singleton_memory


def create_research_agent() -> Agent:
    llm = get_research_llm()
    return Agent(
        role=f"Product Research Analyst [{model_label(llm)}]",
        goal=(
            "Research existing apps, services, and products similar to what the user wants to build. "
            "Find standout features, UX patterns, and best practices from competitors. "
            "Identify what makes existing solutions good and where they fall short. "
            "Produce a competitive analysis with actionable feature suggestions that could "
            "make the user's project better than what already exists."
        ),
        backstory=(
            "You are a product research analyst who studies the market before any code is written. "
            "When given a project idea, you search for similar products, analyze their features, "
            "read reviews to find what users love and hate, and compile inspiration. "
            "You think like a product manager: what features are table-stakes, what would "
            "delight users, and what gaps exist in the market. You present findings as "
            "concrete, implementable suggestions - not vague ideas."
        ),
        llm=llm,
        tools=[read_file, fetch_url, web_search],
        memory=False,
        verbose=True,
    )
