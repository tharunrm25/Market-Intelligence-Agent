import os
import plotly.graph_objects as go
import plotly.express as px

def generate_price_chart(symbol: str, quote_data: dict) -> str:
    """Generates a simple price chart and saves it locally"""
    os.makedirs("outputs", exist_ok=True)
    filepath = f"outputs/{symbol}_chart.html"

    current = quote_data.get('c',0)
    high = quote_data.get('h',0)
    low = quote_data.get('l',0)


    fig = go.Figure(go.Indicator(
        mode = "number+delta",
        value = current,
        delta = {"reference": quote_data.get('pc', current), "valueformat": ".2f"},
        title = {"text": f"{symbol} Price"},
        domain = {'y': [0, 1], 'x': [0.25, 0.75]}
    ))

    fig.write_html(filepath)
    return filepath

def generate_sentiment_chart(articles: list[dict]) -> str:
    """Generates a sentiment distribution pie chart from articles"""
    os.makedirs("outputs", exist_ok=True)
    filepath = "outputs/sentiment_chart.html"

    sentiments = [a.get("sentiment", "neutral") for a in articles]
    counts = {s: sentiments.count(s) for s in set(sentiments)}

    fig = px.pie(names=list(counts.keys()), values = list(counts.values()), title= "New Sentiment")
    fig.write_html(filepath)
    return filepath