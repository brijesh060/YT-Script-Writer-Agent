import os
from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()

@tool
def internet_search(query: str) -> str:
    """Search the internet for facts, stats, and examples about a topic.
    Use this to research before writing any YouTube script.
    Input should be a clear search query string."""
    from tavily import TavilyClient   # ← import inside so patch is active
    client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])
    results = client.search(query, max_results=5)

    output = ""
    for r in results["results"]:
        output += f"Title: {r['title']}\nContent: {r['content']}\nURL: {r['url']}\n\n"
    return output