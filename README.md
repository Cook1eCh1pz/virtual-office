# Virtual Office

**A software company made of AI agents.** You describe a product idea. A business analyst agent interviews you, a researcher studies what already exists, a planner writes the plan, and teams of paired developer agents run real sprints with review gates and retrospectives. Every project gets its own folder, git repo and GitHub repo.

> Personal project · Apr – May 2026 · Prototype, paused at an architecture decision
> Case study and trailer: **[armanekingen.com/work/virtual-office](https://www.armanekingen.com/work/virtual-office)**

## Why I built it

Every AI "software team" I looked at was designed by AI, for AI, with no grounding in how real teams actually ship software. I've worked as a Scrum Master, and I wanted to build one the other way round: copy a real office, process by process, and see whether the ceremonies that work for people also work for agents.

So the design started from real roles, not agent abstractions:

- **A business analyst / product owner** takes the client's request and keeps asking questions until the client says *"yes, that's exactly what I meant, I just couldn't word it."* It is the only agent that talks to the user.
- **Verification after each stage**, borrowed from waterfall. Requirements always change. If you come back with a new idea mid-sprint, it's noted and raised at the next gate instead of derailing the team.
- **XP pair programming.** One developer writes, a second reviews, and a third person reviews and talks to the other teams.
- **Many small teams, like a real company.** Big projects get several dev teams, each with its own mini Scrum Master. A master TPM merges their documentation into one record of the whole project.
- **A retrospective agent paired with critical-path analysis.** It finds where time and tokens were wasted and feeds the lessons into the next sprint.
- **A researcher that looks at what already exists.** If you're building something, it probably exists already, so the job is to beat it.

The second question was cost. I started with $22 of API credit, so every design choice also had to answer: can a mix of cheap and local models do this without the bill exploding?

## The crew

| Agent | Scope | Job |
|---|---|---|
| Business Analyst | Singleton | Interviews you and writes the requirements |
| Product Research Analyst | Singleton | Studies comparable products, writes a research report |
| Spec Writer | Singleton | Writes the shared design system, API contracts and tech decisions |
| Master Planner | Singleton | Turns requirements into epics, stories, estimates and sprints, and picks a model tier per team |
| Master TPM / Scrum Master | Singleton | Runs the sprint, tracks status, reports up |
| Retrospective / CPM Analyst | Singleton | Finds bottlenecks and token waste, feeds lessons into the next sprint |
| Project Q&A Assistant | Singleton | Answers your questions about a finished project |
| Developer A (Writer) | Per team | Writes the code |
| Developer B (Pair Reviewer) | Per team | Pair-reviews A's code, XP style |
| Reviewer / Cross-Team Liaison | Per team | Reviews against the specs, rejects, and messages other teams |
| Mini TPM / Doc Writer | Per team | Keeps the team's docs and status reports |

## How a project runs

```
You ──▶ Business Analyst ──▶ Research ──▶ Specs ──▶ Master Planner ──▶ effort level (low / medium / full)
                                                                          │
           ┌──────────────────────────── each sprint ─────────────────────┘
           ▼
   Dev teams (A writes ▸ B pair-reviews ▸ Reviewer checks ▸ Mini TPM documents)
           │      ▲ lateral messages between teams
           ▼
   Master TPM ──▶ Retrospective ──▶ Verification gate ──▶ approve, or roll back with change requests
                        │                                     
                        └── lessons + token report fed into the next sprint
```

After every sprint the project is committed and pushed to its own GitHub repo, with a generated README and description. When the project is done, a chat agent answers questions about it. Unfinished projects can be resumed.

## How it evolved

The system was built over five working sessions, each followed by a "battle test" on a real project idea.

**1. Habit tracker (first run).** The system went from a one-line idea to a working CLI in three sprints for $2.32. That run also surfaced a stream of errors: file-writing failures, CrewAI tracing spam, and a memory module that quietly wanted an OpenAI key. I swapped the memory to free local embeddings (fastembed) so the system needs nothing beyond Anthropic.

**2. Expense tracker CLI.** It worked, but it cost about $6, the repo was created but never pushed, and the finished project was hard to use. That run added a folder and GitHub repo per project, a generated README, and a post-project chat agent. It also brought in local models: I installed Qwen 2.5 Coder through Ollama to cut cost.

**3. DevDash, a real-time terminal dashboard (stress test).** It completed 2 of 5 sprints: 4,458 lines across 34 Python files, with pair review, gates and retros all working. It also produced the most important finding so far. **Qwen couldn't handle CrewAI tool calling: it tried 17 times, then reported the sprint as done when it wasn't.** Developers moved to Claude Haiku, and Qwen kept reviews and docs. I then audited which agents weren't doing the job they were designed for. The retro agent wasn't: it was guessing at costs. Rather than cut it, I rewired it with real token counts per crew and exact pricing, so it could make real efficiency calls. That night cost about $12, which led to an all-Haiku default, with Sonnet only for the planner.

**4. Effort levels and resume.** Research was thorough but expensive, so the BA now suggests an effort level (low, medium or full) before work starts. Projects can be continued, and the planner assigns each team a model tier based on how hard its work is.

**5. MindMatch, a full-stack dating platform for neurodivergent users.** This was the first web app, and the run that broke the idea. The backend worked, but the frontend was a plain white page: the MBTI quiz didn't work, profile forms rejected valid choices, and photos didn't load. All the research the system had done never showed up in the product. For comparison, I gave the same description to a single Claude Code session, and it produced a better app.

## What I learned

The diagnosis was the most useful thing the project produced:

- **Agents worked in silos.** To save tokens, the research was condensed before reaching developers, and the important detail was lost. I added a spec stage (design system, API contracts, tech decisions) that is injected into every agent. It helped, but not enough.
- **Specs are aspirational; code drifts.** Each team built to the spec, but no team ever read another team's actual code. The frontend called fields that the backend didn't return, so buttons did nothing.
- **One brain beats a committee for coherence.** Claude Code did better because research, planning and building all happened in one context. Splitting work across teams buys parallelism and costs coherence, and for a coherent product that trade isn't worth it yet.
- **Local models aren't ready for agent tool use** at the 7B–14B size. They're fine for reviews and docs, but not for the hands-on work.
- **The ceremonies themselves worked.** Pair review caught real bugs (a route-ordering mistake that broke `/profiles/me`, a missing auth check on profile reads). The gates and retros did their jobs. What failed was the hand-off between teams, not the process.

The project is paused at an architecture decision. The leading option keeps the "office" for the thinking (BA → research → specs → planner) and replaces the parallel dev teams with one strong model that builds file by file, reading its own output as it goes. Those lessons shaped my next project, ARGUS: the AI proposes, and plain code and a human decide.

## Mixed model fleet

| Model | Used for |
|---|---|
| Claude Sonnet | Master Planner (complex decomposition) |
| Claude Haiku | Default: BA, developers, TPM, research, retro, gate, chat |
| Qwen 2.5 Coder (local, Ollama) | Reviewer and Mini TPM (no heavy tool use) |

Real token counts are captured per crew, printed live, and written to a `cost_report.md` for every project.

## Layout

```
agents/     agent definitions (singleton/, team/, specialist/)
crews/      CrewAI crews: BA, research, spec, planning, TPM, dev team, gate, lateral, retro
flows/      main_flow.py, the end-to-end CrewAI flow with typed Pydantic hand-offs and token tracking
models/     Pydantic models for requirements, plans, reviews, gates and retros
config/     LLM fleet (llm.py) and project paths (settings.py)
tools/      file I/O, git and GitHub ops, web search, URL fetch, doc generation
memory/     local embeddings for agent memory (fastembed)
docs/       sample sprint reports, reviews, gate results and retros
projects/   everything the battle-test runs produced
output/     the very first run (habit tracker); its commit history is on the output-history branch
ROADMAP.md  post-prototype ideas: cross-project learning, sandboxed test runs, CI/CD agent and more
```

## Running it

Requires Python 3.10+, an Anthropic API key, optionally [Ollama](https://ollama.com) with `qwen2.5-coder`, and the GitHub CLI (`gh`) for per-project repos.

```bash
pip install -e ".[tui,dev]"
echo "ANTHROPIC_API_KEY=sk-ant-..." > .env
echo "CREWAI_TRACING_ENABLED=false" >> .env
python main.py                    # menu: new project or continue one
python main.py "a habit tracker"  # start straight from an idea
```

## Stack

Python · CrewAI · Claude Haiku and Sonnet · Ollama (Qwen 2.5 Coder) · Pydantic · fastembed · Textual · GitHub CLI · pytest

---

Built by [Arman Ekingen](https://www.armanekingen.com).
