from crewai import Agent
from config.llm import get_planning_llm, get_llm, model_label
from memory.setup import get_singleton_memory


def create_master_planner(use_sonnet: bool = True) -> Agent:
    llm = get_planning_llm() if use_sonnet else get_llm(max_tokens=8192, temperature=0.5)
    return Agent(
        role=f"Master Planner [{model_label(llm)}]",
        goal=(
            "Read the structured requirements document and decompose the project into epics, "
            "user stories, and tasks. Identify natural workstreams. Decide how many parallel "
            "dev teams to spawn based on scope. Produce a ProjectPlan."
        ),
        backstory=(
            "You are a principal architect and project planner. You identify coupling boundaries "
            "in requirements to find independent workstreams. You size stories using T-shirt sizing "
            "and estimate hours. You design team topology so teams can work in parallel with "
            "minimal cross-team dependencies. For small projects, you use a single team. "
            "For larger projects, you split into 2-3 teams along natural module boundaries."
        ),
        llm=llm,
        tools=[],
        memory=False,
        verbose=True,
    )
