import json
import time
from crewai.flow.flow import Flow, listen, start, router
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from models.requirements import RequirementsDoc
from models.planning import ProjectPlan
from models.gate import GateResult, GateDecision, ChangeRequest
from models.retro import SprintRetro
from models.review import ReviewResult
from crews.ba_crew import create_ba_crew
from crews.planning_crew import create_planning_crew
from crews.dev_team_crew import create_dev_team_crew
from crews.tpm_crew import create_tpm_crew, create_readme_crew
from crews.gate_crew import create_gate_crew
from crews.research_crew import create_research_crew
from crews.spec_crew import create_spec_crew
from crews.retro_crew import create_retro_crew
import subprocess
from pathlib import Path
from config.settings import get_docs_dir, get_output_dir


class SprintCostLog(BaseModel):
    sprint_number: int
    crew_name: str
    team_id: str = ""
    start_time: float = 0.0
    end_time: float = 0.0
    duration_seconds: float = 0.0
    input_tokens: int = 0
    output_tokens: int = 0
    success: bool = True
    error: str = ""


class VirtualOfficeState(BaseModel):
    project_idea: str = ""
    effort: str = "full"  # "low", "medium", "full"
    requirements: Optional[RequirementsDoc] = None
    research_report: str = ""
    project_plan: Optional[ProjectPlan] = None
    current_sprint: int = 0
    max_sprints: int = 5
    team_reports: List[str] = Field(default_factory=list)
    gate_result: Optional[GateResult] = None
    completed: bool = False
    # Cost and performance tracking
    cost_log: List[SprintCostLog] = Field(default_factory=list)
    # Track which tasks are done across sprints
    completed_task_ids: List[str] = Field(default_factory=list)
    # Lateral communication log
    lateral_messages: List[Dict] = Field(default_factory=list)
    # Track current sprint's task IDs for revision rollback
    current_sprint_task_ids: List[str] = Field(default_factory=list)
    # Store last retrospective for feeding lessons into next sprint
    last_retro: Optional[SprintRetro] = None
    # Reviewer rejection notes for gate visibility
    reviewer_rejections: List[str] = Field(default_factory=list)


def run_crew_with_tracking(crew, crew_name: str, state: VirtualOfficeState,
                           sprint: int = 0, team_id: str = "", max_retries: int = 2):
    """Run a crew with error recovery and performance logging."""
    log_entry = SprintCostLog(
        sprint_number=sprint,
        crew_name=crew_name,
        team_id=team_id,
        start_time=time.time(),
    )

    for attempt in range(max_retries + 1):
        try:
            result = crew.kickoff()
            log_entry.end_time = time.time()
            log_entry.duration_seconds = log_entry.end_time - log_entry.start_time
            log_entry.success = True
            # Capture real token usage from CrewAI
            if hasattr(result, 'token_usage') and result.token_usage:
                usage = result.token_usage
                log_entry.input_tokens = getattr(usage, 'total_tokens', 0) - getattr(usage, 'completion_tokens', 0) if hasattr(usage, 'total_tokens') else 0
                log_entry.output_tokens = getattr(usage, 'completion_tokens', 0) if hasattr(usage, 'completion_tokens') else 0
                # If it's a dict instead
                if isinstance(usage, dict):
                    log_entry.input_tokens = usage.get('prompt_tokens', 0) or usage.get('total_tokens', 0)
                    log_entry.output_tokens = usage.get('completion_tokens', 0)
            state.cost_log.append(log_entry)
            # Print running token tally
            total_in = sum(e.input_tokens for e in state.cost_log)
            total_out = sum(e.output_tokens for e in state.cost_log)
            print(
                f"[Tokens] {crew_name}: "
                f"in={log_entry.input_tokens:,} out={log_entry.output_tokens:,} | "
                f"Running total: in={total_in:,} out={total_out:,}"
            )
            time.sleep(8)  # Pause between crews to let memory API calls settle
            return result
        except Exception as e:
            if attempt < max_retries:
                print(f"\n[Virtual Office] {crew_name} failed (attempt {attempt + 1}/{max_retries + 1}): {e}")
                print(f"[Virtual Office] Retrying in 10s...")
                time.sleep(10)  # Longer wait on failure — likely hit rate limit
            else:
                log_entry.end_time = time.time()
                log_entry.duration_seconds = log_entry.end_time - log_entry.start_time
                log_entry.success = False
                log_entry.error = str(e)
                state.cost_log.append(log_entry)
                print(f"\n[Virtual Office] {crew_name} failed after {max_retries + 1} attempts: {e}")
                raise


def push_to_github(sprint: int):
    """Stage all files, commit, and push to GitHub after each sprint."""
    from config.settings import get_output_dir
    cwd = str(get_output_dir())

    # Stage everything
    subprocess.run(["git", "add", "-A"], cwd=cwd, capture_output=True, timeout=60)

    # Commit only if there's something staged
    status = subprocess.run(["git", "status", "--porcelain"], cwd=cwd,
                             capture_output=True, text=True, timeout=30)
    if status.stdout.strip():
        subprocess.run(["git", "commit", "-m", f"feat: sprint {sprint} complete"],
                       cwd=cwd, capture_output=True, timeout=60)

    # Push
    result = subprocess.run(["git", "push", "-u", "origin", "main"],
                             cwd=cwd, capture_output=True, text=True, timeout=60)
    if result.returncode == 0:
        print(f"[Virtual Office] Sprint {sprint} pushed to GitHub.")
    else:
        print(f"[Virtual Office] GitHub push failed (non-blocking): {result.stderr.strip()}")


def save_state(state: VirtualOfficeState):
    """Serialize flow state to disk for resume capability."""
    state_path = get_output_dir() / "vo_state.json"
    state_path.write_text(state.model_dump_json(indent=2), encoding="utf-8")
    print(f"[Virtual Office] State saved to {state_path}")


def load_state(project_dir: Path) -> VirtualOfficeState:
    """Load flow state from a project directory."""
    state_path = project_dir / "vo_state.json"
    try:
        return VirtualOfficeState.model_validate_json(state_path.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"[Virtual Office] Failed to load state from {state_path}: {e}")
        print("[Virtual Office] The state file may be corrupted. Starting fresh may be needed.")
        raise


def determine_effort(requirements: RequirementsDoc) -> str:
    """Heuristic + optional LLM call to suggest effort level.

    Scoring:
    - Feature count, complexity keywords, functional requirements count
    - Clear low/high → return immediately
    - Borderline → quick Haiku call for final decision
    """
    score = 0

    # Feature count
    feature_count = len(requirements.functional_requirements) if requirements.functional_requirements else 0
    score += min(feature_count, 10)  # cap contribution at 10

    # Complexity keywords in summary/requirements
    complexity_keywords = [
        "real-time", "realtime", "websocket", "authentication", "auth",
        "payment", "stripe", "ai", "machine learning", "ml", "neural",
        "multi-tenant", "microservice", "distributed", "blockchain",
        "encryption", "oauth", "kubernetes", "docker", "ci/cd",
    ]
    text_blob = (requirements.summary + " " + " ".join(
        fr.description for fr in (requirements.functional_requirements or [])
    )).lower()
    keyword_hits = sum(1 for kw in complexity_keywords if kw in text_blob)
    score += keyword_hits * 2

    # Non-functional requirements add complexity
    nfr_count = len(requirements.non_functional_requirements) if requirements.non_functional_requirements else 0
    score += nfr_count

    # Decision thresholds
    if score <= 5:
        suggestion = "low"
        reason = "Simple project with few features and no complex integrations."
    elif score <= 12:
        suggestion = "medium"
        reason = "Moderate complexity — several features or some integrations."
    else:
        suggestion = "full"
        reason = "Complex project with many features or advanced integrations."

    # Borderline cases (score 5-7 or 11-13): use quick LLM call for refinement
    if 5 <= score <= 7 or 11 <= score <= 13:
        try:
            from crewai import LLM
            llm = LLM(model="anthropic/claude-haiku-4-5-20251001", max_tokens=100, temperature=0.2, drop_params=True)
            prompt = (
                f"Rate this project's complexity as exactly one word: low, medium, or full.\n"
                f"Project: {requirements.summary}\n"
                f"Features: {feature_count}, NFRs: {nfr_count}, keyword hits: {keyword_hits}\n"
                f"Answer with ONLY one word: low, medium, or full"
            )
            response = llm.call([{"role": "user", "content": prompt}])
            answer = str(response).strip().lower()
            if answer in ("low", "medium", "full"):
                suggestion = answer
                reason = f"AI-refined suggestion (borderline heuristic score: {score})."
        except Exception:
            pass  # Stick with heuristic

    # Present to user
    effort_descriptions = {
        "low": "Minimal research, Haiku planner, 2 sprints max, auto-approve gates",
        "medium": "Standard research, Haiku planner, 3 sprints max, manual gates",
        "full": "Deep research, Sonnet planner, up to 5 sprints, full gate reviews",
    }

    print(f"\n{'=' * 60}")
    print("  EFFORT LEVEL SUGGESTION")
    print(f"{'=' * 60}")
    print(f"\n  Recommended: [{suggestion.upper()}]")
    print(f"  Reason: {reason}")
    print(f"\n  Options:")
    for level, desc in effort_descriptions.items():
        marker = " *" if level == suggestion else "  "
        print(f"   {marker}[{level[0].upper()}] {level.capitalize()}: {desc}")
    print()

    choice = input(f"  Select effort level [L/M/F] (Enter = {suggestion}): ").strip().lower()
    if choice.startswith("l"):
        return "low"
    elif choice.startswith("m"):
        return "medium"
    elif choice.startswith("f"):
        return "full"
    return suggestion


def save_cost_report(state: VirtualOfficeState):
    """Write cost/performance report with real token usage and estimated cost."""
    get_docs_dir().mkdir(parents=True, exist_ok=True)

    # Pricing per 1M tokens (Haiku default, Sonnet for planner)
    HAIKU_INPUT = 0.25    # $/M input tokens
    HAIKU_OUTPUT = 1.25   # $/M output tokens
    SONNET_INPUT = 3.00
    SONNET_OUTPUT = 15.00

    report_lines = ["# Virtual Office - Performance & Cost Report\n"]

    total_duration = sum(e.duration_seconds for e in state.cost_log)
    total_input = sum(e.input_tokens for e in state.cost_log)
    total_output = sum(e.output_tokens for e in state.cost_log)
    failures = sum(1 for e in state.cost_log if not e.success)

    # Estimate cost (planner uses Sonnet, rest uses Haiku)
    total_cost = 0.0
    for e in state.cost_log:
        if e.crew_name == "Project Planning":
            cost = (e.input_tokens * SONNET_INPUT + e.output_tokens * SONNET_OUTPUT) / 1_000_000
        else:
            cost = (e.input_tokens * HAIKU_INPUT + e.output_tokens * HAIKU_OUTPUT) / 1_000_000
        total_cost += cost

    report_lines.append(f"**Total crews executed:** {len(state.cost_log)}")
    report_lines.append(f"**Total duration:** {total_duration:.1f}s")
    report_lines.append(f"**Total input tokens:** {total_input:,}")
    report_lines.append(f"**Total output tokens:** {total_output:,}")
    report_lines.append(f"**Estimated API cost:** ${total_cost:.4f}")
    report_lines.append(f"**Failures:** {failures}\n")
    report_lines.append("| Sprint | Crew | Team | Duration | In Tokens | Out Tokens | Status |")
    report_lines.append("|--------|------|------|----------|-----------|------------|--------|")

    for entry in state.cost_log:
        status = "OK" if entry.success else f"FAIL: {entry.error[:40]}"
        report_lines.append(
            f"| {entry.sprint_number} | {entry.crew_name} | "
            f"{entry.team_id or '-'} | {entry.duration_seconds:.1f}s | "
            f"{entry.input_tokens:,} | {entry.output_tokens:,} | {status} |"
        )

    report_path = get_docs_dir() / "cost_report.md"
    report_path.write_text("\n".join(report_lines), encoding="utf-8")


class VirtualOfficeFlow(Flow[VirtualOfficeState]):
    """
    Master orchestration flow:
      requirements_elicitation -> product_research -> project_planning
        -> execute_sprint -> merge_reports -> verification_gate -> (loop or complete)
    """

    @start()
    def requirements_elicitation(self):
        """BA Agent conducts structured elicitation with the user."""
        crew = create_ba_crew(self.state.project_idea)
        result = run_crew_with_tracking(crew, "BA Elicitation", self.state)
        reqs = result.pydantic
        # Fallback: if pydantic parsing failed, try the output JSON file
        if reqs is None or not getattr(reqs, 'functional_requirements', None):
            req_file = get_docs_dir() / "requirements.json"
            if req_file.exists():
                print("[Virtual Office] Pydantic parse failed, loading from requirements.json...")
                raw = json.loads(req_file.read_text(encoding="utf-8"))
                reqs = RequirementsDoc(**raw)
            else:
                raw_text = result.raw or ""
                try:
                    raw = json.loads(raw_text)
                    reqs = RequirementsDoc(**raw)
                    print("[Virtual Office] Recovered requirements from raw LLM output.")
                except Exception:
                    raise RuntimeError("BA crew failed to produce valid RequirementsDoc. Check LLM output.")
        self.state.requirements = reqs
        return result

    @listen(requirements_elicitation)
    def suggest_effort(self, _):
        """Suggest effort level based on project complexity."""
        self.state.effort = determine_effort(self.state.requirements)
        # Cap sprints based on effort
        if self.state.effort == "low":
            self.state.max_sprints = 2
        elif self.state.effort == "medium":
            self.state.max_sprints = 3
        # "full" keeps default (5)
        return self.state.effort

    @listen(suggest_effort)
    def product_research(self, _):
        """Research agent studies competitors and suggests features (runs on Haiku)."""
        if self.state.effort == "low":
            print("\n[Virtual Office] Skipping research (low effort mode).")
            self.state.research_report = ""
            return None
        crew = create_research_crew(
            requirements_json=self.state.requirements.model_dump_json(),
        )
        result = run_crew_with_tracking(crew, "Product Research", self.state)
        self.state.research_report = result.raw or ""
        print("\n[Virtual Office] Product research complete. See docs/research_report.md")
        return result

    @listen(product_research)
    def generate_specs(self, _):
        """Generate shared spec documents (design system, API contracts, tech decisions)."""
        effort = self.state.effort
        if effort == "low":
            print("\n[Virtual Office] Skipping spec generation (low effort mode).")
            return None

        req_json = self.state.requirements.model_dump_json()
        research = self.state.research_report or ""

        crew = create_spec_crew(req_json, research, effort=effort)
        try:
            result = run_crew_with_tracking(crew, "Spec Generation", self.state)
            print("\n[Virtual Office] Spec documents generated in docs/")
            return result
        except Exception as e:
            print(f"\n[Virtual Office] Spec generation failed (non-blocking): {e}")
            return None

    @listen(generate_specs)
    def project_planning(self, _):
        """Master Planner breaks down requirements into teams and sprints."""
        req_json = self.state.requirements.model_dump_json()
        research_context = (
            f"\n\nProduct Research Insights:\n{self.state.research_report[:3000]}"
            if self.state.research_report else ""
        )
        # Append API contracts so planner can reference exact field names in task descriptions
        api_contracts_path = get_docs_dir() / "api_contracts.md"
        api_context = ""
        if api_contracts_path.exists():
            api_text = api_contracts_path.read_text(encoding="utf-8")[:2000]
            api_context = f"\n\n=== API CONTRACTS (reference these exact field names in task descriptions) ===\n{api_text}\n=== END API CONTRACTS ==="
        crew = create_planning_crew(req_json + research_context + api_context, effort=self.state.effort)
        result = None
        try:
            result = run_crew_with_tracking(crew, "Project Planning", self.state)
        except Exception as e:
            print(f"[Virtual Office] Planning crew raised an error: {e}")
            print("[Virtual Office] Attempting to recover plan from output file...")
        # Load plan from the JSON file written by output_file
        plan = None
        plan_file = get_docs_dir() / "project_plan.json"
        if plan_file.exists():
            try:
                raw = json.loads(plan_file.read_text(encoding="utf-8"))
                plan = ProjectPlan(**raw)
                print("[Virtual Office] Loaded project plan from project_plan.json")
            except Exception as e:
                print(f"[Virtual Office] Failed to parse project_plan.json: {e}")
        # Fallback: try parsing the raw LLM output text
        if plan is None and result is not None:
            raw_text = result.raw or ""
            # Strip markdown fences if present
            if "```json" in raw_text:
                raw_text = raw_text.split("```json")[-1].split("```")[0]
            elif "```" in raw_text:
                raw_text = raw_text.split("```")[1].split("```")[0]
            # Try to extract JSON object from text (find first { to last })
            if "{" in raw_text:
                start = raw_text.index("{")
                end = raw_text.rindex("}") + 1
                raw_text = raw_text[start:end]
            try:
                raw = json.loads(raw_text.strip())
                plan = ProjectPlan(**raw)
                print("[Virtual Office] Recovered plan from raw LLM output.")
            except Exception:
                pass
        if plan is None:
            raise RuntimeError(
                "Planner failed to produce a valid ProjectPlan. "
                "Neither the output file nor the raw LLM output could be parsed."
            )
        self.state.project_plan = plan
        # Cap sprint count based on effort
        if self.state.project_plan.sprint_count > self.state.max_sprints:
            self.state.project_plan.sprint_count = self.state.max_sprints
        self.state.current_sprint = 1
        return result

    @listen(project_planning)
    def execute_sprint(self, _):
        """Execute teams for the current sprint with proper task allocation."""
        plan = self.state.project_plan
        sprint = self.state.current_sprint
        total_sprints = plan.sprint_count
        self.state.team_reports = []
        self.state.current_sprint_task_ids = []

        print(f"\n[Virtual Office] === Sprint {sprint}/{total_sprints} ===")

        # Build context prefixes from retro and gate feedback
        context_prefix = self._build_sprint_context()

        # Build task_id -> acceptance_criteria lookup from user stories
        ac_lookup = {}
        for epic in plan.epics:
            for story in epic.stories:
                for task in story.tasks:
                    if story.acceptance_criteria:
                        ac_lookup[task.id] = story.acceptance_criteria

        # Build shared context from spec docs (graceful — works even without them)
        shared_context_parts = []
        # Project summary for all teams
        if self.state.requirements:
            shared_context_parts.append(
                f"=== PROJECT CONTEXT ===\n{self.state.requirements.summary[:500]}\n=== END PROJECT CONTEXT ==="
            )
        # API contracts for all teams
        api_path = get_docs_dir() / "api_contracts.md"
        if api_path.exists():
            api_text = api_path.read_text(encoding="utf-8")[:1500]
            shared_context_parts.append(
                f"=== API CONTRACTS (use these exact field names and paths) ===\n{api_text}\n=== END API CONTRACTS ==="
            )
        # Design system loaded per-team (frontend only) below

        base_shared_context = "\n\n".join(shared_context_parts)

        for team in plan.teams:
            # Collect all tasks for this team
            all_tasks = []
            for epic_id in team.epics:
                epic = next((e for e in plan.epics if e.id == epic_id), None)
                if epic:
                    for story in epic.stories:
                        for task in story.tasks:
                            if task.id not in self.state.completed_task_ids:
                                all_tasks.append(task)

            if not all_tasks:
                print(f"[Virtual Office] Team {team.team_id}: No remaining tasks, skipping.")
                continue

            # Allocate tasks for this sprint: divide evenly across sprints
            remaining_sprints = total_sprints - sprint + 1
            tasks_this_sprint = all_tasks[:max(1, len(all_tasks) // remaining_sprints)]

            task_specs = []
            task_ids_this_sprint = []
            for task in tasks_this_sprint:
                ac = ac_lookup.get(task.id)
                ac_str = ""
                if ac:
                    ac_str = "\nAcceptance Criteria:\n" + "\n".join(f"  - {c}" for c in ac)
                task_specs.append(
                    f"Task {task.id}: {task.title}\n"
                    f"Description: {task.description}\n"
                    f"Estimated hours: {task.estimated_hours}\n"
                    f"Dependencies: {', '.join(task.dependencies) if task.dependencies else 'None'}"
                    f"{ac_str}"
                )
                task_ids_this_sprint.append(task.id)

            # Build team-specific shared context
            team_context = base_shared_context
            is_frontend = any(kw in team.team_id.lower() for kw in ("frontend", "ui"))
            if is_frontend:
                ds_path = get_docs_dir() / "design_system.md"
                if ds_path.exists():
                    ds_text = ds_path.read_text(encoding="utf-8")[:1500]
                    team_context += (
                        f"\n\n=== DESIGN SYSTEM (use these exact colors, spacing, and component patterns) ===\n"
                        f"{ds_text}\n=== END DESIGN SYSTEM ==="
                    )

            combined_spec = team_context + "\n\n" + context_prefix + "\n\n---\n\n".join(task_specs)
            print(f"[Virtual Office] Team {team.team_id}: {len(tasks_this_sprint)} tasks this sprint")

            crew = create_dev_team_crew(team.team_id, combined_spec, sprint,
                                        model_tier=getattr(team, "model_tier", "code"))
            retries = 1 if self.state.effort == "low" else 2
            try:
                result = run_crew_with_tracking(
                    crew, "Dev Team", self.state,
                    sprint=sprint, team_id=team.team_id,
                    max_retries=retries,
                )
                # Mark tasks as completed
                self.state.completed_task_ids.extend(task_ids_this_sprint)
                self.state.current_sprint_task_ids.extend(task_ids_this_sprint)

                # Fix #4: Capture reviewer rejections
                self._capture_review_findings(result, team.team_id)

                report_path = f"docs/team_{team.team_id}_sprint_{sprint}.md"
                self.state.team_reports.append(report_path)
            except Exception as e:
                print(f"[Virtual Office] Team {team.team_id} failed: {e}")

        # Fix #3: Scan for lateral communication files
        self._scan_lateral_files(sprint)

        return self.state.team_reports

    def _build_sprint_context(self) -> str:
        """Build context prefix from retro lessons and gate revision feedback."""
        parts = []

        # Fix #1: Revision context from gate change requests
        if (self.state.gate_result
                and self.state.gate_result.decision == GateDecision.REVISE):
            revision_lines = []
            if self.state.gate_result.feedback:
                revision_lines.append(f"GATE FEEDBACK: {self.state.gate_result.feedback}")
            for cr in self.state.gate_result.change_requests:
                revision_lines.append(
                    f"CHANGE REQUEST ({cr.priority}): {cr.description} "
                    f"[affects: {', '.join(cr.affected_requirements)}]"
                )
            if revision_lines:
                parts.append(
                    "=== REVISION REQUIRED ===\n"
                    + "\n".join(revision_lines)
                    + "\n=== END REVISION CONTEXT ===\n"
                )

        # Fix #2: Lessons from previous sprint's retrospective
        if self.state.last_retro:
            retro = self.state.last_retro
            lesson_lines = []
            for bn in retro.bottlenecks:
                lesson_lines.append(
                    f"- BOTTLENECK ({bn.agent_role}): {bn.issue} -> {bn.recommendation}"
                )
            for imp in retro.improvements:
                lesson_lines.append(f"- IMPROVEMENT: {imp}")
            for ll in retro.lessons_learned:
                lesson_lines.append(f"- LESSON: {ll}")
            if lesson_lines:
                parts.append(
                    "=== LESSONS FROM PREVIOUS SPRINT ===\n"
                    + "\n".join(lesson_lines[:10])
                    + "\n=== END LESSONS ===\n"
                )

        return "\n".join(parts) + "\n" if parts else ""

    def _capture_review_findings(self, result, team_id: str):
        """Extract reviewer rejections from dev team crew result."""
        try:
            if result and hasattr(result, 'tasks_output'):
                for task_out in result.tasks_output:
                    if (task_out.pydantic
                            and isinstance(task_out.pydantic, ReviewResult)
                            and not task_out.pydantic.approved):
                        review = task_out.pydantic
                        critical = [f for f in review.findings
                                    if f.severity == "critical"]
                        self.state.reviewer_rejections.append(
                            f"Team {team_id} REJECTED: {review.summary}. "
                            f"Critical findings: {len(critical)}"
                        )
        except Exception:
            pass  # Non-blocking — don't break sprint on parse error

    def _scan_lateral_files(self, sprint: int):
        """Scan docs/ for lateral communication files from reviewers."""
        try:
            docs_dir = get_docs_dir()
            if not docs_dir.exists():
                return
            for lf in docs_dir.glob("lateral_*.md"):
                content = lf.read_text(encoding="utf-8")
                parts = lf.stem.split("_")  # lateral_teamA_teamB_topic
                self.state.lateral_messages.append({
                    "from_team": parts[1] if len(parts) > 1 else "unknown",
                    "to_team": parts[2] if len(parts) > 2 else "unknown",
                    "topic": content[:200],
                    "file": str(lf),
                })
        except Exception:
            pass

    @listen(execute_sprint)
    def merge_reports(self, _):
        """Master TPM consolidates team reports."""
        crew = create_tpm_crew(self.state.current_sprint, self.state.team_reports)
        result = run_crew_with_tracking(
            crew, "TPM Merge", self.state, sprint=self.state.current_sprint,
        )
        return result

    @listen(merge_reports)
    def run_retrospective(self, _):
        """Retrospective + CPM agent analyzes sprint performance."""
        if self.state.effort == "low":
            print(f"\n[Virtual Office] Skipping retrospective (low effort mode).")
            save_state(self.state)
            push_to_github(self.state.current_sprint)
            return None
        sprint = self.state.current_sprint
        # Build cost summary for this sprint
        sprint_logs = [e for e in self.state.cost_log if e.sprint_number == sprint]
        total_sprint_in = sum(e.input_tokens for e in sprint_logs)
        total_sprint_out = sum(e.output_tokens for e in sprint_logs)
        total_project_in = sum(e.input_tokens for e in self.state.cost_log)
        total_project_out = sum(e.output_tokens for e in self.state.cost_log)
        cost_summary_lines = [
            f"Sprint {sprint} token usage: {total_sprint_in:,} in / {total_sprint_out:,} out",
            f"Project total so far: {total_project_in:,} in / {total_project_out:,} out",
            "",
        ]
        for entry in sprint_logs:
            status = "OK" if entry.success else f"FAILED: {entry.error[:80]}"
            cost_summary_lines.append(
                f"- {entry.crew_name} (Team {entry.team_id or 'N/A'}): "
                f"{entry.duration_seconds:.1f}s | "
                f"in={entry.input_tokens:,} out={entry.output_tokens:,} | {status}"
            )
        cost_summary = "\n".join(cost_summary_lines)

        crew = create_retro_crew(
            sprint_number=sprint,
            project_report_path=f"docs/project_sprint_{sprint}.md",
            cost_log_summary=cost_summary,
        )
        try:
            result = run_crew_with_tracking(
                crew, "Retrospective", self.state, sprint=sprint,
            )
            # Fix #2: Store retro for next sprint's context
            if result and result.pydantic:
                self.state.last_retro = result.pydantic
            print(f"\n[Virtual Office] Sprint {sprint} retrospective complete.")
            return result
        except Exception as e:
            print(f"\n[Virtual Office] Retrospective failed (non-blocking): {e}")
            return None
        finally:
            save_state(self.state)
            push_to_github(sprint)

    @listen(run_retrospective)
    def verification_gate(self, _):
        """Pause for user review via BA agent."""
        if self.state.effort == "low":
            # Auto-approve on low effort
            self.state.gate_result = GateResult(
                gate_name=f"sprint_{self.state.current_sprint}",
                sprint_number=self.state.current_sprint,
                decision=GateDecision.APPROVE,
                summary="Auto-approved (low effort mode)",
            )
            return self.state.gate_result
        plan = self.state.project_plan
        total_tasks = sum(
            1
            for epic in plan.epics
            for story in epic.stories
            for task in story.tasks
        )
        completed = len(self.state.completed_task_ids)

        progress = (
            f"Sprint {self.state.current_sprint} of {plan.sprint_count} complete.\n"
            f"Teams: {len(plan.teams)}\n"
            f"Tasks completed this session: {completed}\n"
            f"Reports: {', '.join(self.state.team_reports)}"
        )

        # Include reviewer rejections for gate visibility
        if self.state.reviewer_rejections:
            rejection_summary = "\n".join(
                f"- {r}" for r in self.state.reviewer_rejections
            )
            progress += f"\n\nReviewer rejections:\n{rejection_summary}"

        # Include any lateral messages from this sprint
        if self.state.lateral_messages:
            lateral_summary = "\n".join(
                f"- Team {m['from_team']} -> Team {m['to_team']}: {m['topic']}"
                for m in self.state.lateral_messages
            )
            progress += f"\n\nCross-team communications:\n{lateral_summary}"

        try:
            crew = create_gate_crew(
                f"sprint_{self.state.current_sprint}",
                self.state.current_sprint,
                progress,
            )
            result = run_crew_with_tracking(
                crew, "Verification Gate", self.state, sprint=self.state.current_sprint,
            )
            gate = result.pydantic
            # Fallback: if pydantic parsing failed, try the output JSON file
            if gate is None or not getattr(gate, 'decision', None):
                gate_file = get_docs_dir() / f"gate_sprint_{self.state.current_sprint}_sprint_{self.state.current_sprint}.json"
                try:
                    if gate_file.exists():
                        raw = json.loads(gate_file.read_text(encoding="utf-8"))
                        gate = GateResult(**raw)
                        print("[Virtual Office] Recovered gate result from JSON file.")
                except Exception:
                    pass
            if gate is None or not getattr(gate, 'decision', None):
                print("[Virtual Office] Gate pydantic parse failed, falling back to manual gate.")
                gate = self._manual_gate(progress)
            self.state.gate_result = gate
        except Exception as e:
            print(f"\n[Virtual Office] Gate crew failed: {e}")
            print(f"\n[Virtual Office] Falling back to manual gate.\n")
            self.state.gate_result = self._manual_gate(progress)
        return self.state.gate_result

    def _manual_gate(self, progress: str) -> GateResult:
        """Fallback gate when the BA crew fails (e.g. rate limits)."""
        print("=" * 60)
        print("  VERIFICATION GATE (manual fallback)")
        print("=" * 60)
        print(f"\n{progress}\n")
        print("Options: [a]pprove  [r]evise  [h]alt")
        choice = input("Your decision: ").strip().lower()
        feedback = ""
        if choice.startswith("r"):
            feedback = input("What should be revised? ").strip()
            decision = GateDecision.REVISE
        elif choice.startswith("h"):
            decision = GateDecision.HALT
        else:
            decision = GateDecision.APPROVE

        return GateResult(
            gate_name=f"sprint_{self.state.current_sprint}",
            sprint_number=self.state.current_sprint,
            decision=decision,
            summary=f"Manual gate: {decision.value}",
            feedback=feedback or None,
        )

    @router(verification_gate)
    def gate_router(self):
        """Route based on gate decision."""
        decision = self.state.gate_result.decision
        if decision == GateDecision.APPROVE:
            if self.state.current_sprint >= self.state.project_plan.sprint_count:
                return "project_complete"
            else:
                return "next_sprint"
        elif decision == GateDecision.REVISE:
            return "revise_sprint"
        else:
            return "project_halted"

    @listen("next_sprint")
    def advance_sprint(self):
        """Increment sprint counter and re-execute."""
        self.state.current_sprint += 1
        self.state.lateral_messages = []
        self.state.reviewer_rejections = []
        return self.execute_sprint(None)

    @listen("revise_sprint")
    def handle_revision(self):
        """Re-execute sprint with gate change request context."""
        # Fix #5: Un-complete current sprint's tasks so they re-run
        for tid in self.state.current_sprint_task_ids:
            if tid in self.state.completed_task_ids:
                self.state.completed_task_ids.remove(tid)
        self.state.current_sprint_task_ids = []
        self.state.reviewer_rejections = []
        # gate_result stays in state — _build_sprint_context reads it
        return self.execute_sprint(None)

    @listen("project_complete")
    def finalize_project(self):
        """Generate README, cost report, and final push to GitHub."""
        self.state.completed = True
        save_cost_report(self.state)
        save_state(self.state)

        # Generate README
        print("\n[Virtual Office] Generating README...")
        req = self.state.requirements
        requirements_summary = req.summary if req else self.state.project_idea
        project_name = req.project_name if req else "Project"
        try:
            crew = create_readme_crew(project_name, requirements_summary)
            run_crew_with_tracking(crew, "README Generation", self.state)
        except Exception as e:
            print(f"[Virtual Office] README generation failed (non-blocking): {e}")

        # Final push with README included
        push_to_github(sprint=self.state.current_sprint)

        print("\n[Virtual Office] Project completed successfully.")
        print(f"[Virtual Office] Project folder: {get_output_dir()}")
        print("[Virtual Office] Cost report: docs/cost_report.md")
        return "Project complete."

    @listen("project_halted")
    def halt_project(self):
        """Handle project halt and save what we have."""
        self.state.completed = True
        save_cost_report(self.state)
        save_state(self.state)
        print("\n[Virtual Office] Project halted by user decision.")
        print("[Virtual Office] Cost report saved to docs/cost_report.md")
        return "Project halted by user decision."

    def resume_from_sprint(self, loaded_state: "VirtualOfficeState"):
        """Resume a previously interrupted project from the next sprint."""
        self.state = loaded_state
        self.state.current_sprint += 1
        print(f"\n[Virtual Office] Resuming project at sprint {self.state.current_sprint}")
        print(f"[Virtual Office] Project: {self.state.project_idea[:80]}")
        self.execute_sprint(None)
