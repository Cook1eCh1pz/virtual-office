# Virtual Office

**A software company made of AI agents.** You type a product idea and Virtual Office staffs it: a business analyst interviews you, a researcher studies comparable products, a planner writes the plan, and teams of paired developer agents run real sprints, with review gates and retrospectives. Each project ends up with its own git repo.

> Personal project · Apr – May 2026 · Prototype, 18 project runs
> Case study and trailer: **[armanekingen.com/work/virtual-office](https://www.armanekingen.com/work/virtual-office)**

## Why I built it

AI coding tools write code, but nothing was modelling the rest of a software team. I wanted to answer two questions:

1. Do the ceremonies I run as a Scrum Master (requirements, sprint planning, pair review, gates, retros) make AI-built software better?
2. Can a mix of Claude and local open-source models cut the AI bill a lot, while taking about the same time or only a little longer?

## The crew

| Agent | Scope | Job |
|---|---|---|
| Business Analyst | Singleton | Interviews you and writes the requirements |
| Product Research Analyst | Singleton | Studies comparable products, writes a research report |
| Master Planner | Singleton | Turns requirements into epics, stories, estimates and sprints |
| Master TPM / Scrum Master | Singleton | Runs the sprint, tracks status, reports up |
| Retrospective / CPM Analyst | Singleton | Finds bottlenecks, feeds lessons into the next sprint |
| Project Q&A Assistant | Singleton | Answers questions about the project's state |
| Developer A (Writer) | Per team | Writes the code |
| Developer B (Pair Reviewer) | Per team | Pair-reviews A's code, XP style |
| Reviewer / Cross-Team Liaison | Per team | Reviews, rejects, and talks to other teams |
| Mini TPM / Doc Writer | Per team | Keeps the team's docs and status reports |

## How a project runs

1. **Elicitation.** The business analyst interviews you until the requirements are clear.
2. **Research and planning.** Comparable products are studied, then a plan is written with epics, estimates and sprints.
3. **Sprints.** Paired developers build, a reviewer checks and a mini-TPM documents. Teams can message each other.
4. **Verification gate.** Approves the work, or sends it back with change requests and rolls back the sprint's tasks.
5. **Retrospective.** Bottlenecks and lessons, fed into the next sprint. Tokens, time and cost are logged for every crew.

## Mixed model fleet

Work is split across models by how hard it is:

- **Claude Haiku** is the default.
- **Claude Sonnet** runs the master planner.
- **Qwen 2.5 Coder (local, through Ollama)** handles reviews, docs and the simplest coding work.

A full sprint cost about **$1.93** in tokens, logged per crew.

## What came out of it

- 18 project runs, from a command-line expense tracker to a real-time terminal tool and a full-stack dating-platform MVP (Next.js, Node, Prisma). Their outputs are in [`projects/`](projects).
- Its own pair review caught real bugs, such as a route-ordering mistake that broke `/profiles/me` and a missing auth check on profile reads.
- Its retro spotted a failed frontend team and prescribed retries and response validation.
- It didn't reach its goal, but it showed me exactly where agent teams break. That shaped my next project, ARGUS: the AI proposes, and plain code and a human decide.

## Layout

```
agents/     agent definitions (singleton/, team/, specialist/)
crews/      CrewAI crews: BA, research, planning, TPM, dev team, gate, lateral, retro, spec
flows/      main_flow.py, the end-to-end CrewAI flow with typed Pydantic hand-offs
models/     Pydantic models for requirements, plans, reviews, gates and retros
config/     LLM fleet (llm.py) and project paths (settings.py)
tools/      file I/O, git and GitHub ops, web search, URL fetch, doc generation
memory/     memory setup
docs/       sample sprint reports, reviews, gate results and retros
projects/   outputs of the 18 project runs
ROADMAP.md  long-term ideas: cross-project learning, sandboxed test runs, CI/CD agent and more
```

## Running it

Requires Python 3.10+, an Anthropic API key, and optionally [Ollama](https://ollama.com) with `qwen2.5-coder` for the local tier. The GitHub CLI (`gh`) is used to create a repo per project.

```bash
pip install -e ".[tui,dev]"
echo "ANTHROPIC_API_KEY=sk-ant-..." > .env
python main.py "a command-line expense tracker"
```

Run `python main.py` with no arguments to get a menu where you can start or resume a project.

## Stack

Python · CrewAI · Claude Haiku and Sonnet · Ollama (Qwen 2.5 Coder) · Pydantic · Textual · GitHub CLI · pytest

---

Built by [Arman Ekingen](https://www.armanekingen.com).
