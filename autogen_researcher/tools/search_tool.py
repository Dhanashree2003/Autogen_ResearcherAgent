import aiohttp
from typing import Dict
from config import SERPER_API_KEY, SERPER_SEARCH_URL

async def search_urls_tool(inputs: dict) -> Dict:
    query = inputs["query"]
    """
    Perform a web search using the Serper API.
    Returns JSON: {"urls": [ { "url": "...", "title": "...", "description": "...", "relevance_score": 0.0 } , ... ]}
    """
    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json",
    }
    payload = {
        "q": query,           # query string
        "num": 10,            # number of results
        "autocorrect": True,
        "type": "search"      # can also use "news" or "shopping"
    }

    async with aiohttp.ClientSession() as session:
        async with session.post(SERPER_SEARCH_URL, headers=headers, json=payload) as resp:
            if resp.status != 200:
                error_text = await resp.text()
                return {"error": f"Serper request failed: {resp.status}", "details": error_text}
            data = await resp.json()

    results = []
    organic_results = data.get("organic", [])
    for i, item in enumerate(organic_results):
        results.append({
            "url": item.get("link"),
            "title": item.get("title"),
            "description": item.get("snippet", ""),
            "relevance_score": round(1.0 - (i * 0.05), 2)  # simple rank-based score
        })

    return {"urls": results}
