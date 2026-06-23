import streamlit as st

def render_sentiment_badge(sentiment: str) -> str:
    colors = {
        "positive": "green",
        "negative": "red",
        "neutral": "grey"
    }
    color = colors.get(sentiment.lower(), "grey")
    return f"<span style='color: white; background-color: {color}; padding: 2px 6px; border-radius: 4px;'>{sentiment.upper()}</span>"

def render_article_card(article: dict):
    with st.container():
        st.markdown(f"**[{article.get('title')}]({article.get('url')})**")
        st.caption(f"{article.get('source')} | {article.get('published_date')}")
        st.write(article.get('summary'))
        st.markdown(render_sentiment_badge(article.get('sentiment', 'neutral')), unsafe_allow_html=True)
        st.divider()

def render_financial_metrics(financial_data: dict):
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Price", f"{financial_data.get('current_price', 'N/A')} {financial_data.get('currency', '')}")
    col2.metric("P/E Ratio", financial_data.get('pe_ratio', 'N/A'))
    col3.metric("Market Cap", f"{financial_data.get('market_cap', 'N/A')}M")
    col4.metric("Recommendation", financial_data.get('analyst_recommendation', 'N/A'))