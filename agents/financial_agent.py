from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from tools.finnhub_tool import get_stock_update, get_company_fundamemtals
from pipeline.prompt_template import FINANCIAL_AGENT_PROMPT

def create_financial_agent() -> LlmAgent:
    return LlmAgent(
        name="financial_agent",
        model="gemini-3.1-flash-lite",
        instruction=FINANCIAL_AGENT_PROMPT,
        output_key="financial_results",
        tools=[
            FunctionTool(get_stock_update),
            FunctionTool(get_company_fundamemtals)
        ]
    )