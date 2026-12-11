from crewai import Agent, Crew, Task, Process
from config.llm import get_research_llm
from config.settings import get_docs_dir


def create_spec_crew(requirements_json: str, research_report: str, effort: str = "full") -> Crew:
    """Generate shared spec documents that keep all teams aligned.

    Effort levels:
    - "medium": only API contracts
    - "full": design system + API contracts + tech decisions
    """
    llm = get_research_llm()  # Haiku — cheap and fast
    docs_dir = get_docs_dir()
    docs_dir.mkdir(parents=True, exist_ok=True)

    spec_writer = Agent(
        role="Technical Spec Writer",
        goal="Generate precise, concrete specification documents that dev teams can follow exactly.",
        backstory=(
            "You are a senior technical architect who writes specs so clear that "
            "any developer can implement them without asking questions. You never "
            "use vague terms — every color has a hex code, every endpoint has exact "
            "field names, every spacing value is in pixels or rem."
        ),
        llm=llm,
        verbose=True,
    )

    tasks = []

    # Task 1: Design System (full effort only)
    if effort == "full":
        design_system_task = Task(
            description=(
                f"Based on the project requirements and research below, generate a complete "
                f"design system specification.\n\n"
                f"REQUIREMENTS:\n{requirements_json[:3000]}\n\n"
                f"RESEARCH FINDINGS:\n{research_report[:2000]}\n\n"
                "Generate a design system with ALL of the following (use exact values, no placeholders):\n\n"
                "## Color Palette\n"
                "- Primary, secondary, accent colors as exact hex codes\n"
                "- Background colors (light/dark variants)\n"
                "- Text colors (primary, secondary, muted)\n"
                "- Status colors (success, warning, error, info)\n\n"
                "## Typography\n"
                "- Font families (specify Google Fonts or system fonts)\n"
                "- Font sizes: h1-h6, body, small, caption (in rem)\n"
                "- Font weights and line heights\n\n"
                "## Spacing & Layout\n"
                "- Spacing scale (xs through 2xl in rem)\n"
                "- Border radius values (sm, md, lg, full)\n"
                "- Max content width, sidebar width\n"
                "- Standard padding for cards, sections, page\n\n"
                "## Component Patterns\n"
                "- Buttons: primary, secondary, ghost — include padding, border, hover states\n"
                "- Cards: padding, shadow, border, border-radius\n"
                "- Input fields: height, padding, border, focus ring\n"
                "- Navigation: height, background, active indicator\n\n"
                "## Theme Tokens\n"
                "- CSS custom properties (--color-primary, --spacing-md, etc.)\n"
                "- Tailwind config values if using Tailwind\n\n"
                "Make choices that match the project's target audience and domain."
            ),
            expected_output="Complete design system specification with exact values.",
            agent=spec_writer,
            output_file=str(docs_dir / "design_system.md"),
        )
        tasks.append(design_system_task)

    # Task 2: API Contracts (medium and full)
    api_contracts_task = Task(
        description=(
            f"Based on the project requirements below, generate a complete API contracts "
            f"specification.\n\n"
            f"REQUIREMENTS:\n{requirements_json[:3000]}\n\n"
            "For EVERY feature in the requirements, define the REST API endpoints needed.\n\n"
            "Format each endpoint as a table:\n\n"
            "### Endpoint Name\n"
            "| Field | Value |\n"
            "|-------|-------|\n"
            "| Method | GET/POST/PUT/DELETE |\n"
            "| Path | /api/v1/... |\n"
            "| Auth | required/optional/none |\n\n"
            "**Request Body:**\n"
            "| Field | Type | Required | Description |\n"
            "|-------|------|----------|-------------|\n"
            "| field_name | string | yes | ... |\n\n"
            "**Response (200):**\n"
            "| Field | Type | Description |\n"
            "|-------|------|-------------|\n"
            "| field_name | string | ... |\n\n"
            "CRITICAL RULES:\n"
            "- Use consistent field naming (camelCase for JSON)\n"
            "- Every field must have an exact name and type\n"
            "- Include pagination fields where relevant (page, limit, total, items)\n"
            "- Include standard error response format\n"
            "- Group endpoints by feature/resource"
        ),
        expected_output="Complete API contracts with exact field names and types for every endpoint.",
        agent=spec_writer,
        output_file=str(docs_dir / "api_contracts.md"),
    )
    tasks.append(api_contracts_task)

    # Task 3: Tech Decisions (full effort only)
    if effort == "full":
        tech_decisions_task = Task(
            description=(
                f"Based on the project requirements below, document all technical decisions.\n\n"
                f"REQUIREMENTS:\n{requirements_json[:3000]}\n\n"
                "Cover ALL of the following:\n\n"
                "## Libraries & Frameworks\n"
                "- Exact package names and versions for frontend and backend\n"
                "- Why each was chosen over alternatives\n\n"
                "## Folder Structure\n"
                "- Complete directory tree for both frontend and backend\n"
                "- Explain the purpose of each top-level directory\n\n"
                "## Architecture Patterns\n"
                "- State management approach\n"
                "- API layer pattern (services, hooks, etc.)\n"
                "- Database schema approach (if applicable)\n"
                "- Authentication flow\n\n"
                "## Conventions\n"
                "- File naming (kebab-case, PascalCase, etc.)\n"
                "- Component structure pattern\n"
                "- Import ordering\n"
                "- Error handling pattern"
            ),
            expected_output="Complete technical decisions document.",
            agent=spec_writer,
            output_file=str(docs_dir / "tech_decisions.md"),
        )
        tasks.append(tech_decisions_task)

    return Crew(
        agents=[spec_writer],
        tasks=tasks,
        process=Process.sequential,
        max_iter=10,
        verbose=True,
    )
