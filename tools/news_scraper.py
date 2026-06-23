import os
import json
import time
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

def search_news(query: str, max_results: int=5, days_back: int=30) -> str:
    """Search the news API for recent articles about query"""
    api_key = os.getenv("NEWS_API_KEY")
    if not api_key:
        return json.dumps({"error": "News API Key missing"})
    
    url = f"https://newsapi.org/v2/everything?q={query}&language=en&sortBy=publishedAt&pageSize={max_results}"
    headers = {"X-API-Key":api_key}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return json.dumps(response.json())
    except Exception as e:
        return json.dumps({"error": str(e)})
    
def scrape_article(url: str) -> str:
    """Scrapes the body text of an article whose url has been given. retries upto 3 times"""
    headers = {"User-Agent":"Mozilla/5.0"}
    for attempt in range(3):
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            paragraphs = soup.find_all("p")
            text = " ".join([p.get_text() for p in paragraphs])
            return json.dumps({"url":url, "content": text[:3000]})
        except Exception:
            time.sleep(1)
    return json.dumps({"error":f"Failed to scarpe {url} after 3 attempts"})
