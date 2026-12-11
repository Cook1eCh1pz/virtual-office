from crewai.tools import tool
import urllib.request
import urllib.parse
import json
import os


@tool("web_search")
def web_search(query: str, num_results: int = 5) -> str:
    """Search the web using Serper API. Returns titles, snippets, and links for the top results."""
    api_key = os.environ.get("SERPER_API_KEY", "")
    if not api_key:
        return "ERROR: SERPER_API_KEY not set. Add it to .env to enable web search."

    payload = json.dumps({"q": query, "num": num_results}).encode("utf-8")
    req = urllib.request.Request(
        "https://google.serper.dev/search",
        data=payload,
        headers={
            "X-API-KEY": api_key,
            "Content-Type": "application/json",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        return f"ERROR: Web search failed: {e}"

    results = []
    for item in data.get("organic", [])[:num_results]:
        results.append(
            f"**{item.get('title', 'No title')}**\n"
            f"{item.get('snippet', 'No snippet')}\n"
            f"URL: {item.get('link', '')}\n"
        )

    if not results:
        return f"No results found for: {query}"

    return "\n---\n".join(results)
