"""Testes do Orchestrator."""
import pytest
from orion.core.orchestrator import Orchestrator
from orion.models import AgentState

@pytest.fixture
def orc():
    return Orchestrator()

def test_initial_state(orc):
    assert orc.state == AgentState.IDLE
    state = orc.get_state()
    assert state["state"] == "idle"
    assert state["has_plan"] is False

@pytest.mark.asyncio
async def test_status_question(orc):
    result = await orc.process_text("como está o projeto?")
    assert "concluído" in result.lower() or "%" in result
