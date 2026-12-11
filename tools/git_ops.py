from crewai.tools import tool
from config.settings import get_output_dir
import subprocess


def _run_git(*args: str) -> str:
    result = subprocess.run(
        ["git"] + list(args),
        cwd=str(get_output_dir()),
        capture_output=True,
        text=True,
        timeout=30,
    )
    output = result.stdout + result.stderr
    if result.returncode != 0:
        return f"ERROR (exit {result.returncode}): {output}"
    return output


@tool("git_init")
def git_init() -> str:
    """Initialize a git repository in the project output directory."""
    return _run_git("init")


@tool("git_commit")
def git_commit(message: str) -> str:
    """Stage all changes and commit with the given message."""
    _run_git("add", "-A")
    return _run_git("commit", "-m", message)


@tool("git_diff")
def git_diff() -> str:
    """Show the diff of all uncommitted changes in the project."""
    return _run_git("diff")


@tool("git_log")
def git_log(count: int = 10) -> str:
    """Show recent git log entries."""
    return _run_git("log", "--oneline", f"-{count}")
