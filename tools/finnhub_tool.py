import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

def get_stock_update(symbol: str) -> str:
    """Fetches real-time stock quote data from Finnhub."""
    api_key = os.getenv("FINNHUB_API_KEY")
    url = f"https://finnhub.io/api/v1/quote?symbol={symbol}&token={api_key}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return json.dumps(response.json())
    except Exception as e:
        return json.dumps({"error":str(e)})
    
def get_company_fundamemtals(symbol: str) -> str:
    """Fetches company fundamentals metrics from finnhub """
    api_key = os.getenv("FINNHUB_API_KEY")
    url = f"https://finnhub.io/api/v1/stock/metric?symbol={symbol}&metric=all&token={api_key}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return json.dumps(response.json())
    except Exception as e:
        return json.dumps({"error": str(e)})