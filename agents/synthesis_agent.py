from pydantic import BaseModel
from google.adk import Agent
from pipeline.prompt_template import SYNTHESIS_AGENT_PROMPT

class SynthesisOutput(BaseModel):
    title: str
    executive_summary: str
    company_overview: str
    financial_analysis: str
    market_sentiment: str
    key_risks: list[str]
    key_opportunities: list[str]
    analyst_recommendation: str
    report_markdown: str

def create_synthesis_agent() -> Agent:
    return Agent(
        name="synthesis_agent",
        model="gemini-3.1-flash-lite",
        instruction=SYNTHESIS_AGENT_PROMPT,
        output_schema=SynthesisOutput
    )