"""Testes do CODER."""
import pytest
from orion.agents.coder import CoderAgent
from orion.events import EventBus

@pytest.fixture
def coder():
    return CoderAgent(EventBus())

@pytest.mark.asyncio
async def test_generates_files(coder, context_with_plan):
    result = await coder.process("", context_with_plan)
    assert result.total_files > 0
    assert result.total_lines > 0
    paths = [f.path for f in result.files]
    assert any("models.py" in p for p in paths)
    assert any("main.py" in p for p in paths)
    assert any("App.tsx" in p for p in paths)
    assert any("README.md" in p for p in paths)
    assert any("Dockerfile" in p for p in paths)
