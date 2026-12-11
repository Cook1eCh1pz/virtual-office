import re
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).parent.parent
PROJECTS_DIR = PROJECT_ROOT / "projects"

MAX_LATERAL_EXCHANGES = 2
GATE_TIMEOUT_SECONDS = 300

# Set at runtime by setup_project_dir() before the flow starts
_output_dir: Path = PROJECT_ROOT / "output"


def get_output_dir() -> Path:
    return _output_dir


def get_docs_dir() -> Path:
    return _output_dir / "docs"


def get_src_dir() -> Path:
    return _output_dir / "src"


def set_project_dir(path: Path) -> Path:
    """Point output dir to an existing project path (for resume)."""
    global _output_dir
    _output_dir = path
    return _output_dir


def setup_project_dir(project_idea: str) -> Path:
    """Create a named project folder from the idea slug + timestamp."""
    global _output_dir
    slug = re.sub(r"[^a-z0-9]+", "-", project_idea.lower().strip())[:40].strip("-")
    timestamp = datetime.now().strftime("%Y%m%d-%H%M")
    _output_dir = PROJECTS_DIR / f"{timestamp}-{slug}"
    _output_dir.mkdir(parents=True, exist_ok=True)
    return _output_dir
