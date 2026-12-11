from crewai import Agent
from config.llm import get_chat_llm, model_label
from tools.file_io import read_file


def create_chat_agent(project_name: str) -> Agent:
    llm = get_chat_llm()
    return Agent(
        role=f"Project Q&A Assistant [{model_label(llm)}]",
        goal=(
            f"Answer questions about the completed '{project_name}' project. "
            "Read the project files to give accurate, helpful answers."
        ),
        backstory=(
            "You are a knowledgeable assistant with full access to the project's source code, "
            "documentation, and reports. You help the user understand what was built, how to "
            "run it, what each part does, and how to extend it. You are concise but thorough."
        ),
        llm=llm,
        tools=[read_file],
        verbose=False,
    )
