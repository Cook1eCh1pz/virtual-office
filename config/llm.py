import os
from crewai import LLM


def get_llm(max_tokens: int = 4096, temperature: float = 0.7) -> LLM:
    """Haiku — default for most agents. Cheap and reliable."""
    return LLM(
        model="anthropic/claude-haiku-4-5-20251001",
        max_tokens=max_tokens,
        temperature=temperature,
        drop_params=True,
    )


def get_planning_llm() -> LLM:
    """Sonnet — only used for Master Planner (needs the brains)."""
    return LLM(
        model="anthropic/claude-sonnet-4-20250514",
        max_tokens=40000,
        temperature=0.5,
        drop_params=True,
    )


def get_research_llm() -> LLM:
    """Haiku — cheap model for research/browsing tasks."""
    return LLM(
        model="anthropic/claude-haiku-4-5-20251001",
        max_tokens=4096,
        temperature=0.7,
        drop_params=True,
    )


def get_local_llm(max_tokens: int = 4096, temperature: float = 0.4) -> LLM:
    """Local Ollama — basic tasks (review, docs). Default: qwen2.5-coder:7b."""
    model_name = os.environ.get("OLLAMA_MODEL", "qwen2.5-coder:7b")
    base_url = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
    return LLM(
        model=f"ollama/{model_name}",
        base_url=base_url,
        max_tokens=max_tokens,
        temperature=temperature,
    )


def get_local_code_llm(max_tokens: int = 8192, temperature: float = 0.3) -> LLM:
    """Local Ollama — code generation tasks. Default: qwen2.5-coder:14b."""
    model_name = os.environ.get("OLLAMA_CODE_MODEL", "qwen2.5-coder:14b")
    base_url = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
    return LLM(
        model=f"ollama/{model_name}",
        base_url=base_url,
        max_tokens=max_tokens,
        temperature=temperature,
    )


def model_label(llm: LLM) -> str:
    """Return a short model name for debug display in agent headings."""
    # e.g. "ollama/qwen2.5-coder:14b" -> "qwen2.5-coder:14b"
    # e.g. "anthropic/claude-haiku-4-5-20251001" -> "haiku-4-5"
    name = llm.model.split("/")[-1]
    # Shorten Anthropic model IDs: claude-haiku-4-5-20251001 -> haiku-4-5
    if name.startswith("claude-"):
        parts = name[len("claude-"):].split("-")
        # Drop trailing date segment (8 digits)
        parts = [p for p in parts if not (len(p) == 8 and p.isdigit())]
        name = "-".join(parts)
    return name


def get_chat_llm() -> LLM:
    """Haiku — used for the post-project chat agent."""
    return LLM(
        model="anthropic/claude-haiku-4-5-20251001",
        max_tokens=2048,
        temperature=0.5,
        drop_params=True,
    )
