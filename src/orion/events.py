"""EventBus — comunicação assíncrona entre agentes."""
from __future__ import annotations
import structlog
from collections.abc import Callable, Awaitable
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from uuid import uuid4

logger = structlog.get_logger()
EventHandler = Callable[["AgentEvent"], Awaitable[None]]

@dataclass(frozen=True)
class AgentEvent:
    agent: str; event_type: str; payload: dict[str, object]
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    correlation_id: str = field(default_factory=lambda: uuid4().hex[:12])

class EventBus:
    def __init__(self) -> None:
        self._handlers: dict[str, list[EventHandler]] = {}
        self._history: list[AgentEvent] = []
    def subscribe(self, event_type: str, handler: EventHandler) -> None:
        self._handlers.setdefault(event_type, []).append(handler)
    async def publish(self, event: AgentEvent) -> None:
        self._history.append(event)
        logger.info("event", agent=event.agent, type=event.event_type)
        for h in self._handlers.get(event.event_type, []):
            try: await h(event)
            except Exception as e: logger.error("handler_err", error=str(e))
    def get_history(self, agent: str | None = None) -> list[dict[str, object]]:
        evts = self._history if not agent else [e for e in self._history if e.agent == agent]
        return [asdict(e) for e in evts]
    def clear(self) -> None: self._history.clear()
