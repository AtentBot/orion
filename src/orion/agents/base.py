"""Classe base abstrata para agentes."""
from __future__ import annotations
from abc import ABC, abstractmethod
import structlog
from orion.events import AgentEvent, EventBus
from orion.models import ConversationContext
logger = structlog.get_logger()

class BaseAgent(ABC):
    name: str = "BASE"
    def __init__(self, event_bus: EventBus) -> None:
        self.event_bus = event_bus
        self._logger = logger.bind(agent=self.name)
    async def emit(self, event_type: str, payload: dict[str, object]) -> None:
        await self.event_bus.publish(AgentEvent(agent=self.name, event_type=event_type, payload=payload))
    @abstractmethod
    async def process(self, input_data: str, context: ConversationContext) -> object: ...
