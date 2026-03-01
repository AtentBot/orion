"""VALIDATOR — Portão de Qualidade. Score < 70% = PROIBIDO prosseguir."""
from __future__ import annotations
from datetime import datetime, timezone
from uuid import uuid4
import structlog
from orion.agents.base import BaseAgent
from orion.events import EventBus
from orion.models import (ConversationContext, ProjectPlan, ValidationBlock, ValidationDecision, ValidationItem, ValidationReport)
logger = structlog.get_logger()

class ValidatorAgent(BaseAgent):
    name = "VALIDATOR"
    def __init__(self, eb: EventBus) -> None: super().__init__(eb)
    async def process(self, input_data: str, context: ConversationContext) -> ValidationReport:
        plan = context.project_plan
        if not plan: return ValidationReport(voice_summary="Sem plano.")
        blocks = [self._entities(plan), self._features(plan), self._ui(plan), self._security(plan), self._rules(plan)]
        total = sum(b.score * b.weight for b in blocks)
        missing = [f"[{b.name}] {i.name}" for b in blocks for i in b.items if i.status == "absent"]
        dec = ValidationDecision.APPROVED if total >= 0.90 else ValidationDecision.ALMOST if total >= 0.70 else ValidationDecision.INCOMPLETE
        pct = int(total * 100)
        voice = f"Projeto {pct}% completo. {'Aprovado!' if dec==ValidationDecision.APPROVED else 'Faltam: '+', '.join(missing[:3])}"
        report = ValidationReport(validation_id=uuid4().hex[:12], project_name=plan.project_name,
            timestamp=datetime.now(timezone.utc).isoformat(), blocks=blocks, total_score=round(total,2),
            decision=dec, missing_items=missing, voice_summary=voice)
        await self.emit("validation", {"score": total, "decision": dec.value})
        return report
    def _entities(self, p: ProjectPlan) -> ValidationBlock:
        items = [ValidationItem(name="Entidades",status="ok" if p.entities else "absent"),
                 ValidationItem(name="Campos tipados",status="ok" if all(e.fields for e in p.entities) else "partial"),
                 ValidationItem(name="Relacionamentos",status="ok" if any(e.relationships for e in p.entities) else "partial")]
        return ValidationBlock(name="Entidades", weight=0.30, score=self._sc(items), items=items)
    def _features(self, p: ProjectPlan) -> ValidationBlock:
        items = [ValidationItem(name="Features",status="ok" if p.features else "absent"),
                 ValidationItem(name="Criteria",status="ok" if all(f.acceptance_criteria for f in p.features) else "partial"),
                 ValidationItem(name="Stories",status="ok" if all(f.user_story for f in p.features) else "partial")]
        return ValidationBlock(name="Funcionalidades", weight=0.25, score=self._sc(items), items=items)
    def _ui(self, p: ProjectPlan) -> ValidationBlock:
        items = [ValidationItem(name="Telas",status="ok" if any(f.screens for f in p.features) else "partial"),
                 ValidationItem(name="Responsivo",status="ok" if p.non_functional.responsive else "partial")]
        return ValidationBlock(name="Interface", weight=0.15, score=self._sc(items), items=items)
    def _security(self, p: ProjectPlan) -> ValidationBlock:
        items = [ValidationItem(name="Roles",status="ok" if p.non_functional.roles else "absent"),
                 ValidationItem(name="Auth",status="ok" if p.non_functional.auth_method else "absent"),
                 ValidationItem(name="Permissões",status="ok" if p.personas else "partial")]
        return ValidationBlock(name="Segurança", weight=0.20, score=self._sc(items), items=items)
    def _rules(self, p: ProjectPlan) -> ValidationBlock:
        items = [ValidationItem(name="Regras",status="ok" if p.business_rules else "partial")]
        return ValidationBlock(name="Regras", weight=0.10, score=self._sc(items), items=items)
    @staticmethod
    def _sc(items: list[ValidationItem]) -> float:
        if not items: return 0.0
        return (sum(1 for i in items if i.status=="ok") + sum(0.5 for i in items if i.status=="partial")) / len(items)
