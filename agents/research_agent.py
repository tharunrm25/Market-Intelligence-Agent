from google.adk import Agent
from tools.news_scraper import search_news, scrape_article
from tools.web_search_tool import search_web
from pipeline.prompt_template import RESEARCH_AGENT_PROMPT

def create_research_agent() -> Agent:
    return Agent(
        name="research_agent",
        model="gemini-3.1-flash-lite",
        instruction=RESEARCH_AGENT_PROMPT,
        output_key="research_results",
        tools=[search_news, scrape_article, search_web]
    )