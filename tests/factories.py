"""Factories para criação de objetos de teste — padrão defaults + overrides."""
from __future__ import annotations

from orion.models import (
    BusinessRule,
    CodeGenerationResult,
    ComplexityAssessment,
    ConversationContext,
    ConversationExchange,
    DeployResult,
    EntityDefinition,
    FeatureDefinition,
    FieldDefinition,
    GeneratedFile,
    JiraEpic,
    JiraStory,
    JiraStructure,
    JiraSubTask,
    NonFunctionalRequirements,
    PersonaDefinition,
    ProgressMetrics,
    ProgressReport,
    ProjectPlan,
    RelationshipDefinition,
    SecurityAssessment,
    SecurityLevel,
    TaskLayer,
    TranscriptionResult,
    ValidationBlock,
    ValidationDecision,
    ValidationItem,
    ValidationReport,
    VoiceResponse,
)


def make_field_definition(**overrides: object) -> FieldDefinition:
    """Cria um FieldDefinition com defaults válidos."""
    defaults: dict[str, object] = {
        "name": "nome",
        "field_type": "string",
        "required": True,
        "max_length": 200,
        "description": "Campo nome",
    }
    defaults.update(overrides)
    return FieldDefinition(**defaults)  # type: ignore[arg-type]


def make_relationship(**overrides: object) -> RelationshipDefinition:
    """Cria um RelationshipDefinition com defaults válidos."""
    defaults: dict[str, object] = {
        "relation_type": "many_to_one",
        "target": "Corretor",
        "field_name": "corretor_id",
    }
    defaults.update(overrides)
    return RelationshipDefinition(**defaults)  # type: ignore[arg-type]


def make_entity_definition(**overrides: object) -> EntityDefinition:
    """Cria um EntityDefinition com defaults válidos."""
    defaults: dict[str, object] = {
        "name": "Lead",
        "description": "Cliente interessado",
        "fields": [
            make_field_definition(name="nome", field_type="string", max_length=200),
            make_field_definition(name="email", field_type="email"),
            make_field_definition(name="telefone", field_type="string"),
        ],
        "relationships": [],
    }
    defaults.update(overrides)
    return EntityDefinition(**defaults)  # type: ignore[arg-type]


def make_persona(**overrides: object) -> PersonaDefinition:
    """Cria um PersonaDefinition com defaults válidos."""
    defaults: dict[str, object] = {
        "name": "Admin",
        "description": "Administrador do sistema",
        "permissions": ["criar", "editar", "excluir"],
    }
    defaults.update(overrides)
    return PersonaDefinition(**defaults)  # type: ignore[arg-type]


def make_feature(**overrides: object) -> FeatureDefinition:
    """Cria um FeatureDefinition com defaults válidos."""
    defaults: dict[str, object] = {
        "name": "Cadastro de Leads",
        "user_story": "Como corretor, quero cadastrar leads para rastrear oportunidades",
        "priority": "high",
        "screens": ["FormLead", "ListaLeads"],
        "acceptance_criteria": ["Campos validados", "Email único", "Telefone formato BR"],
    }
    defaults.update(overrides)
    return FeatureDefinition(**defaults)  # type: ignore[arg-type]


def make_business_rule(**overrides: object) -> BusinessRule:
    """Cria um BusinessRule com defaults válidos."""
    defaults: dict[str, object] = {
        "rule": "Lead só pode ser excluído por admin",
        "entities_affected": ["Lead"],
        "rule_type": "validation",
    }
    defaults.update(overrides)
    return BusinessRule(**defaults)  # type: ignore[arg-type]


def make_nfr(**overrides: object) -> NonFunctionalRequirements:
    """Cria um NonFunctionalRequirements com defaults válidos."""
    defaults: dict[str, object] = {
        "responsive": True,
        "auth_method": "jwt",
        "roles": ["admin", "corretor"],
    }
    defaults.update(overrides)
    return NonFunctionalRequirements(**defaults)  # type: ignore[arg-type]


def make_project_plan(**overrides: object) -> ProjectPlan:
    """Cria um ProjectPlan completo com defaults válidos."""
    defaults: dict[str, object] = {
        "project_name": "imobiliaria-crm",
        "display_name": "CRM Imobiliária",
        "description": "Sistema de gestão de leads para imobiliária",
        "domain": "imobiliária",
        "personas": [
            make_persona(name="Admin", description="Gerente"),
            make_persona(name="Corretor", description="Vendedor", permissions=["criar", "editar"]),
        ],
        "entities": [
            make_entity_definition(
                name="Lead",
                description="Cliente interessado",
                fields=[
                    make_field_definition(name="nome", max_length=200),
                    make_field_definition(name="email", field_type="email"),
                    make_field_definition(name="telefone"),
                    make_field_definition(name="status"),
                ],
                relationships=[make_relationship(target="Corretor", field_name="corretor_id")],
            ),
            make_entity_definition(
                name="Imovel",
                description="Imóvel disponível",
                fields=[
                    make_field_definition(name="titulo"),
                    make_field_definition(name="endereco"),
                    make_field_definition(name="preco", field_type="float"),
                    make_field_definition(name="tipo"),
                ],
            ),
            make_entity_definition(
                name="Corretor",
                description="Corretor de imóveis",
                fields=[
                    make_field_definition(name="nome"),
                    make_field_definition(name="creci"),
                ],
            ),
        ],
        "features": [
            make_feature(name="Cadastro de Leads", priority="high"),
            make_feature(
                name="Gestão de Imóveis",
                user_story="Como admin, quero cadastrar imóveis para o catálogo",
                priority="high",
                screens=["FormImovel", "ListaImoveis"],
                acceptance_criteria=["Campos validados", "Preço > 0", "Upload de fotos"],
            ),
            make_feature(
                name="Dashboard",
                user_story="Como admin, quero ver métricas de vendas",
                priority="medium",
                screens=["Dashboard"],
                acceptance_criteria=["Gráficos de leads por mês", "Funil de vendas"],
            ),
        ],
        "business_rules": [
            make_business_rule(),
            make_business_rule(rule="Preço do imóvel deve ser positivo", entities_affected=["Imovel"]),
        ],
        "non_functional": make_nfr(),
        "conversation_rounds": 4,
        "confidence_score": 0.92,
    }
    defaults.update(overrides)
    return ProjectPlan(**defaults)  # type: ignore[arg-type]


def make_security_assessment(**overrides: object) -> SecurityAssessment:
    """Cria um SecurityAssessment com defaults válidos."""
    defaults: dict[str, object] = {
        "classification": SecurityLevel.SAFE,
        "risk_level": 1,
        "proceed": True,
    }
    defaults.update(overrides)
    return SecurityAssessment(**defaults)  # type: ignore[arg-type]


def make_complexity(**overrides: object) -> ComplexityAssessment:
    """Cria um ComplexityAssessment com defaults válidos."""
    defaults: dict[str, object] = {
        "estimated_entities": 3,
        "estimated_endpoints": 12,
        "estimated_screens": 6,
        "within_limits": True,
    }
    defaults.update(overrides)
    return ComplexityAssessment(**defaults)  # type: ignore[arg-type]


def make_validation_item(**overrides: object) -> ValidationItem:
    """Cria um ValidationItem com defaults válidos."""
    defaults: dict[str, object] = {"name": "Entidades", "status": "ok", "details": ""}
    defaults.update(overrides)
    return ValidationItem(**defaults)  # type: ignore[arg-type]


def make_validation_block(**overrides: object) -> ValidationBlock:
    """Cria um ValidationBlock com defaults válidos."""
    defaults: dict[str, object] = {
        "name": "Entidades",
        "weight": 0.30,
        "score": 1.0,
        "items": [make_validation_item()],
    }
    defaults.update(overrides)
    return ValidationBlock(**defaults)  # type: ignore[arg-type]


def make_validation_report(**overrides: object) -> ValidationReport:
    """Cria um ValidationReport com defaults válidos."""
    defaults: dict[str, object] = {
        "validation_id": "abc123",
        "project_name": "imobiliaria-crm",
        "total_score": 0.85,
        "decision": ValidationDecision.ALMOST,
        "voice_summary": "Projeto 85% completo.",
    }
    defaults.update(overrides)
    return ValidationReport(**defaults)  # type: ignore[arg-type]


def make_jira_subtask(**overrides: object) -> JiraSubTask:
    """Cria um JiraSubTask com defaults válidos."""
    defaults: dict[str, object] = {
        "summary": "[DB] Tabelas Lead",
        "layer": TaskLayer.DB,
        "estimated_hours": 2.0,
    }
    defaults.update(overrides)
    return JiraSubTask(**defaults)  # type: ignore[arg-type]


def make_jira_story(**overrides: object) -> JiraStory:
    """Cria um JiraStory com defaults válidos."""
    defaults: dict[str, object] = {
        "summary": "Cadastro de Leads",
        "user_story": "Como corretor, quero cadastrar leads",
        "acceptance_criteria": ["Campos validados", "Email único"],
        "story_points": 3,
        "sub_tasks": [
            make_jira_subtask(summary="[DB] Tabelas Lead", layer=TaskLayer.DB),
            make_jira_subtask(summary="[API] Endpoints Lead", layer=TaskLayer.API),
            make_jira_subtask(summary="[UI] Componentes Lead", layer=TaskLayer.UI),
            make_jira_subtask(summary="[TEST] Testes Lead", layer=TaskLayer.TEST),
        ],
    }
    defaults.update(overrides)
    return JiraStory(**defaults)  # type: ignore[arg-type]


def make_jira_epic(**overrides: object) -> JiraEpic:
    """Cria um JiraEpic com defaults válidos."""
    defaults: dict[str, object] = {
        "summary": "Gestão de Lead",
        "description": "Módulo Lead",
        "stories": [make_jira_story()],
    }
    defaults.update(overrides)
    return JiraEpic(**defaults)  # type: ignore[arg-type]


def make_jira_structure(**overrides: object) -> JiraStructure:
    """Cria um JiraStructure com defaults válidos."""
    defaults: dict[str, object] = {
        "project_key": "ORION",
        "epics": [make_jira_epic()],
        "total_stories": 1,
        "total_subtasks": 4,
        "total_story_points": 3,
        "voice_summary": "Criei 1 épico, 1 story, 4 sub-tasks, 3 pontos.",
    }
    defaults.update(overrides)
    return JiraStructure(**defaults)  # type: ignore[arg-type]


def make_generated_file(**overrides: object) -> GeneratedFile:
    """Cria um GeneratedFile com defaults válidos."""
    defaults: dict[str, object] = {
        "path": "backend/src/main.py",
        "content": "# generated",
        "language": "python",
    }
    defaults.update(overrides)
    return GeneratedFile(**defaults)  # type: ignore[arg-type]


def make_code_generation_result(**overrides: object) -> CodeGenerationResult:
    """Cria um CodeGenerationResult com defaults válidos."""
    defaults: dict[str, object] = {
        "files": [make_generated_file()],
        "total_files": 1,
        "total_lines": 10,
        "tests_passed": True,
    }
    defaults.update(overrides)
    return CodeGenerationResult(**defaults)  # type: ignore[arg-type]


def make_deploy_result(**overrides: object) -> DeployResult:
    """Cria um DeployResult com defaults válidos."""
    defaults: dict[str, object] = {
        "github_url": "https://github.com/orion-user/imobiliaria-crm",
        "frontend_url": "http://localhost:3000",
        "backend_url": "http://localhost:8000/api",
        "docs_url": "http://localhost:8000/docs",
        "commits_count": 8,
        "health_check_passed": True,
        "voice_summary": "Projeto pronto!",
    }
    defaults.update(overrides)
    return DeployResult(**defaults)  # type: ignore[arg-type]


def make_progress_metrics(**overrides: object) -> ProgressMetrics:
    """Cria um ProgressMetrics com defaults válidos."""
    defaults: dict[str, object] = {
        "total_tasks": 10,
        "done": 7,
        "in_progress": 2,
        "blocked": 1,
        "percentage": 70.0,
    }
    defaults.update(overrides)
    return ProgressMetrics(**defaults)  # type: ignore[arg-type]


def make_progress_report(**overrides: object) -> ProgressReport:
    """Cria um ProgressReport com defaults válidos."""
    defaults: dict[str, object] = {
        "project_name": "imobiliaria-crm",
        "metrics": make_progress_metrics(),
        "current_phase": "coding",
        "current_agent": "CODER",
        "voice_summary": "70% concluído.",
    }
    defaults.update(overrides)
    return ProgressReport(**defaults)  # type: ignore[arg-type]


def make_transcription_result(**overrides: object) -> TranscriptionResult:
    """Cria um TranscriptionResult com defaults válidos."""
    defaults: dict[str, object] = {
        "text": "Quero um sistema de CRM para imobiliária",
        "language": "pt",
        "confidence": 0.95,
    }
    defaults.update(overrides)
    return TranscriptionResult(**defaults)  # type: ignore[arg-type]


def make_voice_response(**overrides: object) -> VoiceResponse:
    """Cria um VoiceResponse com defaults válidos."""
    defaults: dict[str, object] = {
        "text": "Projeto pronto!",
        "audio_url": "",
        "agent": "DEPLOYER",
    }
    defaults.update(overrides)
    return VoiceResponse(**defaults)  # type: ignore[arg-type]


def make_conversation_exchange(**overrides: object) -> ConversationExchange:
    """Cria um ConversationExchange com defaults válidos."""
    defaults: dict[str, object] = {
        "question": "Qual o objetivo do sistema?",
        "answer": "CRM para imobiliária",
        "agent": "ANALYST",
    }
    defaults.update(overrides)
    return ConversationExchange(**defaults)  # type: ignore[arg-type]


def make_conversation_context(**overrides: object) -> ConversationContext:
    """Cria um ConversationContext com defaults válidos."""
    defaults: dict[str, object] = {}
    defaults.update(overrides)
    return ConversationContext(**defaults)  # type: ignore[arg-type]
