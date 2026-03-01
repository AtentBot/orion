"""Testes do VALIDATOR."""
import pytest
from orion.agents.validator import ValidatorAgent
from orion.events import EventBus
from orion.models import ConversationContext, ProjectPlan, ValidationDecision

@pytest.fixture
def validator():
    return ValidatorAgent(EventBus())

@pytest.mark.asyncio
async def test_complete_plan_approved(validator, context_with_plan):
    report = await validator.process("", context_with_plan)
    assert report.total_score >= 0.70
    assert report.decision in (ValidationDecision.APPROVED, ValidationDecision.ALMOST)

@pytest.mark.asyncio
async def test_empty_plan_incomplete(validator):
    ctx = ConversationContext()
    ctx.project_plan = ProjectPlan(project_name="vazio")
    report = await validator.process("", ctx)
    assert report.decision == ValidationDecision.INCOMPLETE
    assert len(report.missing_items) > 0

@pytest.mark.asyncio
async def test_no_plan(validator):
    report = await validator.process("", ConversationContext())
    assert "Sem plano" in report.voice_summary
