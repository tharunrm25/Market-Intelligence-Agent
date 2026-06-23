import json
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

def search_web(query : str, max_results: int = 5) -> str:
    """Scrapes DuckDuckGo HTML for general web search results."""
    url = "https://html.duckduckgo.com/html/"
    headers = {
        "User-Agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    data = {"q" : query}

    try:
        response = requests.post(url, headers=headers, data=data, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        results = []

        for result in soup.select(".result")[:max_results]:
            title_node = result.select_one(".result__title")
            url_node = result.select_one(".result__url")
            snippet_node = result.select_one(".result__snippet")

            if title_node and url_node:
                results.append({
                    "title" : title_node.get_text(strip=True),
                    "url" : url_node.get_text(strip=True),
                    "snippet" : snippet_node.get_text(strip=True)
                    })
        
        return json.dumps({"results":results})
    except Exception as e:
        return json.dumps({"error":str(e)})