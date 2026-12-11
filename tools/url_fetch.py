from crewai.tools import tool
import urllib.request


@tool("fetch_url")
def fetch_url(url: str) -> str:
    """Fetch text content from a URL. Returns the first 10000 characters."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "VirtualOffice/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.read().decode("utf-8", errors="replace")[:10000]
    except Exception as e:
        return f"ERROR fetching {url}: {e}"
