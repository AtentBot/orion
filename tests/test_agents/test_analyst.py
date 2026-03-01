"""Testes do ANALYST."""
import pytest
from orion.agents.analyst import AnalystAgent, AnalysisResult
from orion.events import EventBus
from orion.models import ConversationContext

@pytest.fixture
def analyst():
    return AnalystAgent(EventBus())

def test_parse_needs_more_info(analyst):
    r = analyst._parse('{"needs_more_info": true, "question": "Qual objetivo?", "round": 1}')
    assert r.needs_more_info is True
    assert "objetivo" in r.question.lower()

def test_parse_invalid_json(analyst):
    r = analyst._parse("Isso não é JSON, mas sim uma pergunta normal")
    assert r.needs_more_info is True
    assert len(r.question) > 0

def test_reset(analyst):
    analyst._round = 5
    analyst.reset()
    assert analyst._round == 0
