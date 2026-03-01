"""GUARDIAN — Segurança. Primeiro a processar todo input."""
from __future__ import annotations
import re
import structlog
from bleach import clean as sanitize_html
from orion.agents.base import BaseAgent
from orion.events import EventBus
from orion.models import ComplexityAssessment, ConversationContext, SecurityAssessment, SecurityLevel
from orion.settings import get_settings
logger = structlog.get_logger()
settings = get_settings()

def sanitize_input(text: str) -> str:
    text = sanitize_html(text, tags=[], strip=True)
    text = re.sub(r"[<>{}|\\^`]", "", text).strip()
    if len(text) > 10_000: raise ValueError("Input > 10.000 chars")
    return text

class GuardianAgent(BaseAgent):
    name = "GUARDIAN"
    BLOCKED: frozenset[str] = frozenset({"pagamento real","diagnóstico médico","arma","vigilância","malware","ransomware","deepfake","trading real"})
    ALERT: frozenset[str] = frozenset({"cpf","rg","cnh","dados pessoais","endereço","whatsapp","sms","localização","biometria","lgpd"})
    GUARDRAILS = ["JWT+refresh","bcrypt 12 rounds","Rate limit 5/min auth","Rate limit 100/min global","Pydantic validation","Parameterized queries","CORS config","Size limit 10MB"]

    def __init__(self, eb: EventBus) -> None: super().__init__(eb)

    async def process(self, input_data: str, context: ConversationContext) -> SecurityAssessment:
        text = sanitize_input(input_data).lower()
        blocked = [k for k in self.BLOCKED if k in text]
        if blocked:
            await self.emit("security_blocked", {"kw": blocked})
            return SecurityAssessment(classification=SecurityLevel.BLOCKED, risk_level=9, risks_identified=blocked, proceed=False,
                alert_message=f"Bloqueado: envolve {', '.join(blocked[:3])}. ORION não gera este tipo de código.")
        alerts = [k for k in self.ALERT if k in text]
        cx = ComplexityAssessment(estimated_entities=max(len(re.findall(r"cadastr|entidade|tabela",text)),1), within_limits=True)
        if alerts:
            await self.emit("security_alert", {"kw": alerts})
            return SecurityAssessment(classification=SecurityLevel.ALERT, risk_level=5, risks_identified=alerts,
                guardrails_required=self.GUARDRAILS, lgpd_applicable=True, complexity=cx, proceed=True,
                conditions=["Criptografia dados sensíveis","Log de acesso","Consentimento LGPD"],
                alert_message=f"Projeto envolve {', '.join(alerts[:3])}. LGPD aplicável. Guardrails serão aplicados.")
        await self.emit("security_safe", {})
        return SecurityAssessment(classification=SecurityLevel.SAFE, risk_level=1, guardrails_required=self.GUARDRAILS, complexity=cx, proceed=True)
