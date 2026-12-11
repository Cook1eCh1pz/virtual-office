import json
from crewai import Crew, Task, Process
from agents.singleton.research_agent import create_research_agent
from config.settings import get_docs_dir


def create_research_crew(requirements_json: str) -> Crew:
    researcher = create_research_agent()
    docs_dir = get_docs_dir()
    docs_dir.mkdir(parents=True, exist_ok=True)

    # Extract key fields from requirements for richer research context
    try:
        reqs = json.loads(requirements_json)
    except (json.JSONDecodeError, TypeError):
        reqs = {}

    project_name = reqs.get("project_name", "Unknown Project")
    summary = reqs.get("summary", "")
    tech_constraints = reqs.get("tech_constraints", [])
    func_reqs = reqs.get("functional_requirements", [])
    target_audience_hints = []
    for fr in func_reqs:
        desc = fr.get("description", "") if isinstance(fr, dict) else str(fr)
        target_audience_hints.append(desc)

    tech_stack_str = ", ".join(tech_constraints) if tech_constraints else "Not specified"
    features_str = "\n".join(f"- {h}" for h in target_audience_hints[:8]) or "See summary"

    competitive_analysis_task = Task(
        description=(
            f"The team is building: {project_name}\n\n"
            f"Project summary:\n{summary}\n\n"
            f"Tech stack: {tech_stack_str}\n\n"
            f"Key features:\n{features_str}\n\n"
            "Do a FOCUSED competitive analysis — maximum 3 web searches. "
            "Find the top 3 most relevant existing tools or products similar to this project. "
            "For each one briefly note: standout features, what users love, what they complain about. "
            "Pay special attention to UI/UX patterns that work well for the target audience. "
            "Be concise — this is a quick scan, not an exhaustive study."
        ),
        expected_output="Brief competitive analysis covering 3 similar products.",
        agent=researcher,
    )

    feature_suggestions_task = Task(
        description=(
            "Based on your competitive research, produce actionable feature suggestions. "
            "Categorize them as:\n"
            "- **Table-stakes**: Features every competitor has, we MUST have these\n"
            "- **Differentiators**: Features that would set us apart from existing solutions\n"
            "- **Delighters**: Unexpected features that would wow users\n"
            "- **Gaps**: Things no competitor does well that we could nail\n\n"
            "For each suggestion, be specific and implementable - not vague. "
            "Include WHY it matters and reference which competitor inspired it.\n\n"
            "Also note any common UI/UX patterns (color schemes, layouts, component styles) "
            "that are standard in this domain."
        ),
        expected_output="Categorized feature suggestions with rationale.",
        agent=researcher,
        context=[competitive_analysis_task],
        output_file=str(docs_dir / "research_report.md"),
    )

    return Crew(
        agents=[researcher],
        tasks=[competitive_analysis_task, feature_suggestions_task],
        process=Process.sequential,
        max_iter=6,
        verbose=True,
    )
