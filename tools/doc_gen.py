from crewai.tools import tool
from config.settings import get_docs_dir


@tool("generate_markdown_doc")
def generate_markdown_doc(filename: str, title: str, content: str) -> str:
    """Generate a markdown document in the docs directory."""
    docs_dir = get_docs_dir()
    docs_dir.mkdir(parents=True, exist_ok=True)
    path = docs_dir / filename
    doc = f"# {title}\n\n{content}\n"
    path.write_text(doc, encoding="utf-8")
    return f"Generated doc: docs/{filename}"


@tool("merge_markdown_docs")
def merge_markdown_docs(filenames: str, output_filename: str) -> str:
    """Merge multiple markdown files (comma-separated) into one combined document."""
    docs_dir = get_docs_dir()
    parts = [f.strip() for f in filenames.split(",")]
    merged = []
    for fname in parts:
        path = docs_dir / fname
        if path.exists():
            merged.append(path.read_text(encoding="utf-8"))
        else:
            merged.append(f"<!-- Missing: {fname} -->")
    combined = "\n\n---\n\n".join(merged)
    out_path = docs_dir / output_filename
    out_path.write_text(combined, encoding="utf-8")
    return f"Merged {len(parts)} docs into docs/{output_filename}"
