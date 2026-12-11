from crewai.tools import tool
from config.settings import get_output_dir


@tool("read_file")
def read_file(file_path: str) -> str:
    """Read a file from the project output directory. Provide a relative path from the project root."""
    full_path = get_output_dir() / file_path
    if not full_path.exists():
        return f"ERROR: File not found: {file_path}"
    return full_path.read_text(encoding="utf-8")


@tool("write_file")
def write_file(file_path: str, content: str = "") -> str:
    """Write content to a file in the project output directory. Creates parent directories if needed.

    REQUIRED: Both arguments must be provided together in a single call:
      - file_path: relative path e.g. 'docs/report.md'
      - content: the full text to write e.g. '# Report\n\nBody here...'

    Do NOT call this with only file_path. Always include the content argument.
    Example: write_file(file_path='docs/report.md', content='# My Report\nDetails...')
    """
    if content is None:
        return (
            "ERROR: 'content' argument is empty or missing. "
            "Call write_file again with BOTH file_path AND content in the same call. "
            f"Example: write_file(file_path='{file_path}', content='your full text here')"
        )
    full_path = get_output_dir() / file_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    full_path.write_text(content, encoding="utf-8")
    return f"Written {len(content)} chars to {file_path}"


@tool("list_directory")
def list_directory(dir_path: str = ".") -> str:
    """List files and directories at the given path within the output directory."""
    full_path = get_output_dir() / dir_path
    if not full_path.exists():
        return f"Directory not found: {dir_path}"
    entries = sorted(full_path.iterdir())
    return "\n".join(
        f"{'[DIR] ' if e.is_dir() else ''}{e.name}" for e in entries
    )


@tool("append_file")
def append_file(file_path: str, content: str) -> str:
    """Append content to an existing file in the output directory."""
    full_path = get_output_dir() / file_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    with open(full_path, "a", encoding="utf-8") as f:
        f.write(content)
    return f"Appended {len(content)} chars to {file_path}"
