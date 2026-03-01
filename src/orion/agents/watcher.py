"""WATCHER — Monitor de Progresso. SEMPRE ouvindo."""
from __future__ import annotations
import structlog
from orion.agents.base import BaseAgent
from orion.events import EventBus
from orion.models import ConversationContext, ProgressMetrics, ProgressReport
logger = structlog.get_logger()
STATUS_KW = {"como está","quantas faltam","qual fase","tem bloqueio","quanto falta","status"}

class WatcherAgent(BaseAgent):
    name = "WATCHER"
    def __init__(self, eb: EventBus) -> None:
        super().__init__(eb); self._metrics = ProgressMetrics()
    async def process(self, input_data: str, context: ConversationContext) -> ProgressReport:
        return self.get_report(context)
    def is_status_question(self, text: str) -> bool:
        return any(q in text.lower().strip() for q in STATUS_KW)
    def get_report(self, ctx: ConversationContext) -> ProgressReport:
        name = ctx.project_plan.project_name if ctx.project_plan else "projeto"
        m = self._metrics; pct = int(m.percentage)
        return ProgressReport(project_name=name, metrics=m, current_phase=ctx.state.value,
            voice_summary=f"{pct}% concluído. {m.done}/{m.total_tasks} tasks. {'Sem bloqueios.' if not m.blocked else f'{m.blocked} bloqueios.'}")
    def update_metrics(self, total: int, done: int, blocked: int=0) -> None:
        pct = (done/total*100) if total > 0 else 0
        self._metrics = ProgressMetrics(total_tasks=total, done=done, blocked=blocked, percentage=round(pct,1))
