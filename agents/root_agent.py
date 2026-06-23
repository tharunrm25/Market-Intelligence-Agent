from google.adk.agents import SequentialAgent
from agents.research_agent import create_research_agent
from agents.financial_agent import create_financial_agent
from agents.synthesis_agent import create_synthesis_agent

def create_root_agent() -> SequentialAgent:
    research = create_research_agent()
    financial = create_financial_agent()
    synthesis = create_synthesis_agent()

    return SequentialAgent(
        name="root_agent",
        sub_agents=[research, financial, synthesis]
    )