import os, requests
from dotenv import load_dotenv
from gemini_service import ConfigError
load_dotenv()

def require_key():
    if not os.getenv("TAVILY_API_KEY"):
        raise ConfigError("TAVILY_API_KEY is missing. Copy .env.example to .env and add your Tavily API key.")

def verify(queries):
    """Returns (findings, error). Findings are web results only; they never prove a site is safe."""
    require_key(); out, err = [], None
    for q in queries[:3]:
        try:
            r = requests.post("https://api.tavily.com/search", headers={"Authorization": f"Bearer {os.environ['TAVILY_API_KEY']}"},
                              json={"query": q, "max_results": 4, "search_depth": "basic"}, timeout=30)
            r.raise_for_status()
            for x in r.json().get("results", []):
                out.append({"query": q, "title": x.get("title", ""), "url": x.get("url", ""), "snippet": (x.get("content") or "")[:300]})
        except (requests.RequestException, ValueError) as e:
            err = f"Web search failed ({type(e).__name__}). Results below may be incomplete."
    return out, err
