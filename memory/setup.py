"""
Memory setup using local sentence-transformers for embeddings (no OpenAI needed)
and Anthropic for memory analysis/extraction.
"""

from crewai import Memory
from config.llm import get_llm

_root_memory = None
_embedder = None


def get_embedder():
    """Lazy-load the fastembed model (ONNX-based, no PyTorch needed)."""
    global _embedder
    if _embedder is None:
        from fastembed import TextEmbedding
        model = TextEmbedding("BAAI/bge-small-en-v1.5")
        def embed(texts):
            return list(model.embed(texts))
        _embedder = embed
    return _embedder


def get_root_memory() -> Memory:
    global _root_memory
    if _root_memory is None:
        _root_memory = Memory(
            embedder=get_embedder(),
            llm=get_llm(max_tokens=1024, temperature=0.3),
            recency_weight=0.3,
            semantic_weight=0.4,
            importance_weight=0.3,
            recency_half_life_days=14,
        )
    return _root_memory


def get_project_memory():
    """Scope: /project -- shared across all agents."""
    return get_root_memory().scope("/project")


def get_team_memory(team_id: str):
    """Scope: /project/teams/{team_id} -- team-private memory."""
    return get_root_memory().scope(f"/project/teams/{team_id}")


def get_agent_memory(team_id: str, role: str):
    """Scope: /project/teams/{team_id}/agents/{role}"""
    return get_root_memory().scope(f"/project/teams/{team_id}/agents/{role}")


def get_singleton_memory(role: str):
    """Scope: /project/singleton/{role} -- for BA, Planner, TPM, Retro."""
    return get_root_memory().scope(f"/project/singleton/{role}")


def get_shared_memory():
    """Scope: /project/shared -- written to by reviewers, readable by all teams."""
    return get_root_memory().scope("/project/shared")


def get_cross_team_slice(team_id: str):
    """A MemorySlice giving a team's reviewer access to own team + shared context."""
    return get_root_memory().slice(
        scopes=[f"/project/teams/{team_id}", "/project/shared"],
        read_only=False,
    )


def remember_shared(content: str):
    """Store information in the shared project memory."""
    get_shared_memory().remember(content)
