"""SCRUM — Decomposição ágil: Epic → Story → SubTask via Jira API."""
from __future__ import annotations
import httpx, structlog
from orion.agents.base import BaseAgent
from orion.events import EventBus
from orion.models import (ConversationContext, IssuePriority, JiraEpic, JiraStory, JiraStructure, JiraSubTask, ProjectPlan, TaskLayer)
from orion.settings import get_settings
logger = structlog.get_logger()
settings = get_settings()

class ScrumAgent(BaseAgent):
    name = "SCRUM"
    def __init__(self, eb: EventBus) -> None: super().__init__(eb)
    async def process(self, input_data: str, context: ConversationContext) -> JiraStructure:
        plan = context.project_plan
        if not plan: return JiraStructure(project_key=settings.jira_project_key, voice_summary="Sem plano.")
        epics = self._decompose(plan)
        ts = sum(len(e.stories) for e in epics)
        tt = sum(len(s.sub_tasks) for e in epics for s in e.stories)
        tp = sum(s.story_points for e in epics for s in e.stories)
        names = ", ".join(e.summary for e in epics)
        await self.emit("jira_created", {"epics": len(epics), "stories": ts})
        return JiraStructure(project_key=settings.jira_project_key, epics=epics, total_stories=ts,
            total_subtasks=tt, total_story_points=tp,
            voice_summary=f"Criei {len(epics)} épicos ({names}), {ts} stories, {tt} sub-tasks, {tp} pontos.")
    def _decompose(self, plan: ProjectPlan) -> list[JiraEpic]:
        epics: list[JiraEpic] = []
        grouped: dict[str, list[int]] = {}
        for i, f in enumerate(plan.features):
            d = next((e.name for e in plan.entities if e.name.lower() in f.name.lower()), plan.domain or "Geral")
            grouped.setdefault(d, []).append(i)
        for domain, idxs in grouped.items():
            stories = []
            for idx in idxs:
                f = plan.features[idx]
                pts = min(max(len(f.acceptance_criteria)+1, 2), 8)
                stories.append(JiraStory(summary=f.name,
                    user_story=f.user_story or f"Como usuário, quero {f.name.lower()}",
                    acceptance_criteria=f.acceptance_criteria or ["Campos validados","Dados persistidos","Mensagens de erro"],
                    story_points=pts, priority=IssuePriority.HIGH if f.priority=="high" else IssuePriority.MEDIUM,
                    sub_tasks=[
                        JiraSubTask(summary=f"[DB] Tabelas {f.name}", layer=TaskLayer.DB),
                        JiraSubTask(summary=f"[API] Endpoints {f.name}", layer=TaskLayer.API, estimated_hours=3.0),
                        JiraSubTask(summary=f"[UI] Componentes {f.name}", layer=TaskLayer.UI, estimated_hours=3.0),
                        JiraSubTask(summary=f"[TEST] Testes {f.name}", layer=TaskLayer.TEST),
                    ]))
            epics.append(JiraEpic(summary=f"Gestão de {domain}", description=f"Módulo {domain}", stories=stories))
        return epics
