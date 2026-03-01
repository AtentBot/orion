"""Testes do DeployerAgent."""
from __future__ import annotations

import pytest

from orion.agents.deployer import DeployerAgent
from orion.events import EventBus
from orion.models import ConversationContext, DeployResult
from tests.factories import make_conversation_context, make_project_plan


@pytest.fixture
def deployer(event_bus: EventBus) -> DeployerAgent:
    return DeployerAgent(event_bus)


@pytest.mark.asyncio
async def test_returns_deploy_result(deployer: DeployerAgent, context_with_plan: ConversationContext) -> None:
    """Verifica que DeployerAgent retorna DeployResult com campos populados."""
    result = await deployer.process("", context_with_plan)
    assert isinstance(result, DeployResult)
    assert result.github_url
    assert result.frontend_url
    assert result.backend_url
    assert result.docs_url
    assert result.health_check_passed is True
    assert result.voice_summary


@pytest.mark.asyncio
async def test_uses_project_name_from_plan(deployer: DeployerAgent, context_with_plan: ConversationContext) -> None:
    """Verifica que o nome do projeto aparece no resultado."""
    result = await deployer.process("", context_with_plan)
    assert "imobiliaria-crm" in result.github_url
    assert "imobiliaria-crm" in result.voice_summary


@pytest.mark.asyncio
async def test_handles_no_plan(deployer: DeployerAgent, empty_context: ConversationContext) -> None:
    """Verifica fallback quando não há plano."""
    result = await deployer.process("", empty_context)
    assert isinstance(result, DeployResult)
    assert "projeto" in result.github_url


@pytest.mark.asyncio
async def test_emits_events(event_bus: EventBus, context_with_plan: ConversationContext) -> None:
    """Verifica que eventos deploy_started e deploy_complete são emitidos."""
    deployer = DeployerAgent(event_bus)
    await deployer.process("", context_with_plan)
    history = event_bus.get_history(agent="DEPLOYER")
    event_types = [e["event_type"] for e in history]
    assert "deploy_started" in event_types
    assert "deploy_complete" in event_types
