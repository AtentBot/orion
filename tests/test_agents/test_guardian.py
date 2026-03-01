"""Testes do GUARDIAN."""
import pytest
from orion.agents.guardian import GuardianAgent, sanitize_input
from orion.events import EventBus
from orion.models import ConversationContext, SecurityLevel

@pytest.fixture
def guardian():
    return GuardianAgent(EventBus())

@pytest.fixture
def ctx():
    return ConversationContext()

def test_sanitize_strips_html():
    assert sanitize_input("<script>alert('x')</script>hello") == "alert('x')hello"

def test_sanitize_max_length():
    with pytest.raises(ValueError):
        sanitize_input("x" * 10_001)

@pytest.mark.asyncio
async def test_safe_input(guardian, ctx):
    r = await guardian.process("Quero um sistema de cadastro de clientes", ctx)
    assert r.classification == SecurityLevel.SAFE
    assert r.proceed is True
    assert r.risk_level <= 3

@pytest.mark.asyncio
async def test_blocked_input(guardian, ctx):
    r = await guardian.process("Crie um sistema de pagamento real com PIX", ctx)
    assert r.classification == SecurityLevel.BLOCKED
    assert r.proceed is False

@pytest.mark.asyncio
async def test_alert_input(guardian, ctx):
    r = await guardian.process("Sistema que coleta CPF e endereço dos clientes", ctx)
    assert r.classification == SecurityLevel.ALERT
    assert r.lgpd_applicable is True
    assert r.proceed is True
    assert len(r.conditions) > 0
