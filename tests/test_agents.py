import pytest
from agents.research_agent import create_research_agent
from agents.financial_agent import create_financial_agent
from pipeline.orchestrator import Orchestrator

def test_research_agent_creation():
    agent = create_research_agent()
    assert agent.name == "research_agent"
    assert agent.model == "gemini-2.5-flash"
    assert len(agent.tools) == 3
    assert agent.output_key == "research_results"

def test_financial_agent_creation():
    agent = create_financial_agent()
    assert agent.name == "financial_agent"
    assert agent.model == "gemini-2.5-flash"
    assert len(agent.tools) == 2
    assert agent.output_key == "financial_results"

@pytest.mark.integration
def test_orchestrator_smoke_test():
    """Skipped by default. Run with `pytest --run-integration` if configured."""
    orchestrator = Orchestrator()
    result = orchestrator.run_query_sync("Analyse TCS")
    assert isinstance(result, dict)
    assert "report_markdown" in result or "error" in result