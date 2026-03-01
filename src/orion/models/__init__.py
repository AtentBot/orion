"""Modelos Pydantic do ORION — validação estrita, zero Any."""
from __future__ import annotations
from datetime import datetime
from enum import StrEnum
from pydantic import BaseModel, ConfigDict, Field

class AgentState(StrEnum):
    IDLE="idle"; LISTENING="listening"; ANALYZING="analyzing"; VALIDATING="validating"
    PLANNING="planning"; CODING="coding"; DEPLOYING="deploying"; MONITORING="monitoring"
    WAITING_USER="waiting_user"; ERROR="error"
class SecurityLevel(StrEnum):
    SAFE="safe"; ALERT="alert"; BLOCKED="blocked"
class ValidationDecision(StrEnum):
    APPROVED="approved"; ALMOST="almost"; INCOMPLETE="incomplete"
class TaskStatus(StrEnum):
    TODO="To Do"; IN_PROGRESS="In Progress"; DONE="Done"; BLOCKED="Blocked"
class TaskLayer(StrEnum):
    DB="DB"; API="API"; UI="UI"; TEST="TEST"; DEVOPS="DEVOPS"
class IssuePriority(StrEnum):
    HIGHEST="Highest"; HIGH="High"; MEDIUM="Medium"; LOW="Low"

class ComplexityAssessment(BaseModel):
    model_config = ConfigDict(frozen=True)
    estimated_entities: int=0; estimated_endpoints: int=0; estimated_screens: int=0; within_limits: bool=True
class SecurityAssessment(BaseModel):
    model_config = ConfigDict(frozen=True)
    classification: SecurityLevel; risk_level: int=Field(ge=0,le=10)
    risks_identified: list[str]=Field(default_factory=list); guardrails_required: list[str]=Field(default_factory=list)
    lgpd_applicable: bool=False; complexity: ComplexityAssessment=Field(default_factory=ComplexityAssessment)
    alert_message: str=""; proceed: bool=True; conditions: list[str]=Field(default_factory=list)

class FieldDefinition(BaseModel):
    name: str; field_type: str="string"; required: bool=True; max_length: int|None=None
    description: str=""; validations: list[str]=Field(default_factory=list)
class RelationshipDefinition(BaseModel):
    relation_type: str="many_to_one"; target: str; field_name: str=""
class EntityDefinition(BaseModel):
    name: str; description: str=""
    fields: list[FieldDefinition]=Field(default_factory=list)
    relationships: list[RelationshipDefinition]=Field(default_factory=list)
class PersonaDefinition(BaseModel):
    name: str; description: str=""; permissions: list[str]=Field(default_factory=list)
class FeatureDefinition(BaseModel):
    name: str; user_story: str=""; priority: str="medium"
    screens: list[str]=Field(default_factory=list); acceptance_criteria: list[str]=Field(default_factory=list)
class BusinessRule(BaseModel):
    rule: str; entities_affected: list[str]=Field(default_factory=list); rule_type: str="validation"
class NonFunctionalRequirements(BaseModel):
    responsive: bool=True; dark_mode: bool=False; auth_method: str="jwt"
    roles: list[str]=Field(default_factory=list); expected_users: str="1-50"
class ProjectPlan(BaseModel):
    project_name: str; display_name: str=""; description: str=""; domain: str=""
    personas: list[PersonaDefinition]=Field(default_factory=list)
    entities: list[EntityDefinition]=Field(default_factory=list)
    features: list[FeatureDefinition]=Field(default_factory=list)
    business_rules: list[BusinessRule]=Field(default_factory=list)
    non_functional: NonFunctionalRequirements=Field(default_factory=NonFunctionalRequirements)
    conversation_rounds: int=0; confidence_score: float=0.0

class ValidationItem(BaseModel):
    name: str; status: str="absent"; details: str=""
class ValidationBlock(BaseModel):
    name: str; weight: float; score: float=0.0; items: list[ValidationItem]=Field(default_factory=list)
class ValidationReport(BaseModel):
    validation_id: str=""; project_name: str=""; timestamp: str=""
    blocks: list[ValidationBlock]=Field(default_factory=list)
    total_score: float=0.0; decision: ValidationDecision=ValidationDecision.INCOMPLETE
    missing_items: list[str]=Field(default_factory=list); voice_summary: str=""

class JiraSubTask(BaseModel):
    key: str=""; summary: str; layer: TaskLayer; status: TaskStatus=TaskStatus.TODO; estimated_hours: float=Field(le=4.0,default=2.0)
class JiraStory(BaseModel):
    key: str=""; summary: str; user_story: str; acceptance_criteria: list[str]=Field(default_factory=list)
    story_points: int=Field(ge=1,le=8,default=3); priority: IssuePriority=IssuePriority.MEDIUM
    sub_tasks: list[JiraSubTask]=Field(default_factory=list); status: TaskStatus=TaskStatus.TODO
class JiraEpic(BaseModel):
    key: str=""; summary: str; description: str=""; stories: list[JiraStory]=Field(default_factory=list)
class JiraStructure(BaseModel):
    project_key: str; epics: list[JiraEpic]=Field(default_factory=list)
    total_stories: int=0; total_subtasks: int=0; total_story_points: int=0; voice_summary: str=""

class GeneratedFile(BaseModel):
    path: str; content: str; language: str="python"
class CodeGenerationResult(BaseModel):
    files: list[GeneratedFile]=Field(default_factory=list); total_files: int=0; total_lines: int=0; tests_passed: bool=False
class DeployResult(BaseModel):
    github_url: str=""; frontend_url: str=""; backend_url: str=""; docs_url: str=""
    commits_count: int=0; health_check_passed: bool=False; voice_summary: str=""
class ProgressMetrics(BaseModel):
    total_tasks: int=0; done: int=0; in_progress: int=0; blocked: int=0
    percentage: float=0.0; velocity: float=0.0; eta_minutes: float=0.0
class ProgressReport(BaseModel):
    project_name: str; metrics: ProgressMetrics=Field(default_factory=ProgressMetrics)
    current_phase: str=""; current_agent: str=""; blockers: list[str]=Field(default_factory=list); voice_summary: str=""
class TranscriptionResult(BaseModel):
    text: str; language: str="pt"; confidence: float=0.0
class VoiceResponse(BaseModel):
    text: str; audio_url: str=""; agent: str=""

class ConversationExchange(BaseModel):
    question: str; answer: str; agent: str; timestamp: str=""
class ConversationContext(BaseModel):
    session_id: str=""; state: AgentState=AgentState.IDLE
    exchanges: list[ConversationExchange]=Field(default_factory=list)
    project_plan: ProjectPlan|None=None; validation_report: ValidationReport|None=None
    jira_structure: JiraStructure|None=None; security_assessment: SecurityAssessment|None=None
    def add_exchange(self, question: str, answer: str, agent: str) -> None:
        self.exchanges.append(ConversationExchange(question=question,answer=answer,agent=agent,timestamp=datetime.now().isoformat()))
    @property
    def full_transcript(self) -> str:
        return "\n".join(f"[{e.agent}] {e.question}\n[USER] {e.answer}" for e in self.exchanges)
