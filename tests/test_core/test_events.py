"""Testes do EventBus."""
import pytest
from orion.events import AgentEvent, EventBus

@pytest.mark.asyncio
async def test_publish_subscribe():
    bus = EventBus()
    received = []
    async def handler(e: AgentEvent): received.append(e)
    bus.subscribe("test_event", handler)
    await bus.publish(AgentEvent(agent="TEST", event_type="test_event", payload={"ok": True}))
    assert len(received) == 1
    assert received[0].agent == "TEST"

@pytest.mark.asyncio
async def test_history():
    bus = EventBus()
    await bus.publish(AgentEvent(agent="A", event_type="e1", payload={}))
    await bus.publish(AgentEvent(agent="B", event_type="e2", payload={}))
    assert len(bus.get_history()) == 2
    assert len(bus.get_history(agent="A")) == 1
    bus.clear()
    assert len(bus.get_history()) == 0
