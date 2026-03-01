"""Orquestrador — State Machine que coordena os 7 agentes."""
import structlog
from orion.agents import GuardianAgent, AnalystAgent, ValidatorAgent, ScrumAgent, CoderAgent, DeployerAgent, WatcherAgent
from orion.events import EventBus
from orion.models import AgentState, ConversationContext, SecurityLevel, ValidationDecision
from orion.voice.manager import VoiceManager
logger = structlog.get_logger()

class Orchestrator:
    def __init__(self) -> None:
        self.event_bus = EventBus()
        self.guardian = GuardianAgent(self.event_bus)
        self.analyst = AnalystAgent(self.event_bus)
        self.validator = ValidatorAgent(self.event_bus)
        self.scrum = ScrumAgent(self.event_bus)
        self.coder = CoderAgent(self.event_bus)
        self.deployer = DeployerAgent(self.event_bus)
        self.watcher = WatcherAgent(self.event_bus)
        self.voice = VoiceManager()
        self.context = ConversationContext()
        self.state = AgentState.IDLE

    async def process_voice(self, audio: bytes) -> str:
        text = await self.voice.transcribe(audio)
        if not text: return "Não entendi. Pode repetir?"
        if self.watcher.is_status_question(text):
            return self.watcher.get_report(self.context).voice_summary
        return await self.run_pipeline(text)

    async def process_text(self, text: str) -> str:
        if self.watcher.is_status_question(text):
            return self.watcher.get_report(self.context).voice_summary
        return await self.run_pipeline(text)

    async def run_pipeline(self, text: str) -> str:
        # 1. GUARDIAN
        self.state = AgentState.LISTENING
        assessment = await self.guardian.process(text, self.context)
        self.context.security_assessment = assessment
        if not assessment.proceed:
            self.state = AgentState.IDLE
            return assessment.alert_message

        # 2. ANALYST
        self.state = AgentState.ANALYZING
        result = await self.analyst.process(text, self.context)
        if result.needs_more_info:
            self.state = AgentState.WAITING_USER
            return result.question
        self.context.project_plan = result.plan

        # 3. VALIDATOR
        self.state = AgentState.VALIDATING
        validation = await self.validator.process("", self.context)
        self.context.validation_report = validation
        if validation.decision == ValidationDecision.INCOMPLETE:
            self.state = AgentState.ANALYZING
            return validation.voice_summary

        # 4. SCRUM
        self.state = AgentState.PLANNING
        jira = await self.scrum.process("", self.context)
        self.context.jira_structure = jira

        # 5. CODER
        self.state = AgentState.CODING
        code = await self.coder.process("", self.context)

        # 6. DEPLOYER
        self.state = AgentState.DEPLOYING
        deploy = await self.deployer.process("", self.context)

        # 7. WATCHER
        self.state = AgentState.MONITORING
        self.watcher.update_metrics(total=jira.total_subtasks, done=jira.total_subtasks)
        report = self.watcher.get_report(self.context)
        self.state = AgentState.IDLE

        return f"{jira.voice_summary}\n\nCódigo: {code.total_files} arquivos, {code.total_lines} linhas.\n\n{deploy.voice_summary}\n\n{report.voice_summary}"

    def get_state(self) -> dict[str, object]:
        return {"state": self.state.value, "has_plan": self.context.project_plan is not None,
                "has_validation": self.context.validation_report is not None, "exchanges": len(self.context.exchanges)}
