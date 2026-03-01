"""ANALYST — Perguntas progressivas para entender a demanda."""
from __future__ import annotations
import json, httpx, structlog
from orion.agents.base import BaseAgent
from orion.events import EventBus
from orion.models import ConversationContext, ProjectPlan
from orion.settings import get_settings
logger = structlog.get_logger()
settings = get_settings()

PROMPT = """Você é o ANALYST do ORION. NUNCA prossiga sem info suficiente. Perguntas progressivas 2-3/rodada. Mínimo 2 rodadas.
Quando completo: JSON ProjectPlan. Quando incompleto: {"needs_more_info":true,"question":"...","round":N}"""

class AnalysisResult:
    def __init__(self, needs_more_info: bool=True, question: str="", plan: ProjectPlan|None=None, round: int=1):
        self.needs_more_info, self.question, self.plan, self.current_round = needs_more_info, question, plan, round

class AnalystAgent(BaseAgent):
    name = "ANALYST"
    def __init__(self, eb: EventBus) -> None:
        super().__init__(eb); self._round = 0
    async def process(self, input_data: str, context: ConversationContext) -> AnalysisResult:
        self._round += 1
        self._logger.info("analyzing", round=self._round)
        msgs = [{"role":"system","content":PROMPT}]
        for ex in context.exchanges:
            msgs.append({"role":"assistant","content":ex.question})
            msgs.append({"role":"user","content":ex.answer})
        msgs.append({"role":"user","content":input_data})
        try:
            async with httpx.AsyncClient(timeout=60.0) as c:
                r = await c.post("https://api.openai.com/v1/chat/completions",
                    headers={"Authorization":f"Bearer {settings.openai_api_key.get_secret_value()}"},
                    json={"model":settings.openai_model,"messages":msgs,"temperature":0.7,"max_tokens":settings.openai_max_tokens})
                r.raise_for_status()
                content = r.json()["choices"][0]["message"]["content"]
            return self._parse(content)
        except Exception as e:
            self._logger.error("fail", error=str(e))
            return AnalysisResult(question="Pode repetir o que precisa?")
    def _parse(self, content: str) -> AnalysisResult:
        try:
            js = content.split("```json")[1].split("```")[0] if "```json" in content else content
            data = json.loads(js.strip())
            if data.get("needs_more_info"):
                return AnalysisResult(question=data.get("question",""), round=data.get("round",self._round))
            return AnalysisResult(needs_more_info=False, plan=ProjectPlan(**data))
        except Exception:
            return AnalysisResult(question=content, round=self._round)
    def reset(self) -> None: self._round = 0
