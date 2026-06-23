import json
from unittest.mock import patch
from tools.news_scraper import search_news, scrape_article
from tools.finnhub_tool import get_stock_quote
from tools.slack_notifier import send_slack_alert

@patch('requests.get')
def test_search_news(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {"articles": [{"title": "Test"}]}
    
    with patch.dict('os.environ', {'NEWS_API_KEY': 'test_key'}):
        res = search_news("Apple")
        data = json.loads(res)
        assert "articles" in data
        assert data["articles"][0]["title"] == "Test"

@patch('requests.get')
def test_scrape_article(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.text = "<html><body><p>Test content.</p></body></html>"
    
    res = scrape_article("http://test.com")
    data = json.loads(res)
    assert data["content"] == "Test content."

@patch('requests.get')
def test_get_stock_quote(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {"c": 150.0}
    
    with patch.dict('os.environ', {'FINNHUB_API_KEY': 'test_key'}):
        res = get_stock_quote("AAPL")
        data = json.loads(res)
        assert data["c"] == 150.0

def test_send_slack_alert_no_webhook():
    with patch.dict('os.environ', clear=True):
        res = send_slack_alert("Test message")
        data = json.loads(res)
        assert data["status"] == "logged_to_console"