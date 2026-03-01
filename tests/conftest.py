"""Fixtures globais de teste."""
import pytest
from orion.events import EventBus
from orion.models import (
    ConversationContext, ProjectPlan, EntityDefinition, FieldDefinition,
    FeatureDefinition, PersonaDefinition, BusinessRule, NonFunctionalRequirements,
    RelationshipDefinition,
)

@pytest.fixture
def event_bus() -> EventBus:
    return EventBus()

@pytest.fixture
def sample_plan() -> ProjectPlan:
    return ProjectPlan(
        project_name="imobiliaria-crm",
        display_name="CRM Imobiliária",
        description="Sistema de gestão de leads para imobiliária",
        domain="imobiliária",
        personas=[
            PersonaDefinition(name="Admin", description="Gerente", permissions=["criar","editar","excluir"]),
            PersonaDefinition(name="Corretor", description="Vendedor", permissions=["criar","editar"]),
        ],
        entities=[
            EntityDefinition(
                name="Lead",
                description="Cliente interessado",
                fields=[
                    FieldDefinition(name="nome", field_type="string", required=True, max_length=200),
                    FieldDefinition(name="email", field_type="email", required=True),
                    FieldDefinition(name="telefone", field_type="string", required=True),
                    FieldDefinition(name="status", field_type="string", required=True),
                ],
                relationships=[RelationshipDefinition(target="Corretor", field_name="corretor_id")],
            ),
            EntityDefinition(
                name="Imovel",
                description="Imóvel disponível",
                fields=[
                    FieldDefinition(name="titulo", field_type="string", required=True),
                    FieldDefinition(name="endereco", field_type="string", required=True),
                    FieldDefinition(name="preco", field_type="float", required=True),
                    FieldDefinition(name="tipo", field_type="string", required=True),
                ],
            ),
            EntityDefinition(
                name="Corretor",
                description="Corretor de imóveis",
                fields=[
                    FieldDefinition(name="nome", field_type="string", required=True),
                    FieldDefinition(name="creci", field_type="string", required=True),
                ],
            ),
        ],
        features=[
            FeatureDefinition(
                name="Cadastro de Leads",
                user_story="Como corretor, quero cadastrar leads para rastrear oportunidades",
                priority="high",
                screens=["FormLead", "ListaLeads"],
                acceptance_criteria=["Campos validados", "Email único", "Telefone formato BR"],
            ),
            FeatureDefinition(
                name="Gestão de Imóveis",
                user_story="Como admin, quero cadastrar imóveis para o catálogo",
                priority="high",
                screens=["FormImovel", "ListaImoveis"],
                acceptance_criteria=["Campos validados", "Preço > 0", "Upload de fotos"],
            ),
            FeatureDefinition(
                name="Dashboard",
                user_story="Como admin, quero ver métricas de vendas",
                priority="medium",
                screens=["Dashboard"],
                acceptance_criteria=["Gráficos de leads por mês", "Funil de vendas"],
            ),
        ],
        business_rules=[
            BusinessRule(rule="Lead só pode ser excluído por admin", entities_affected=["Lead"]),
            BusinessRule(rule="Preço do imóvel deve ser positivo", entities_affected=["Imovel"]),
        ],
        non_functional=NonFunctionalRequirements(
            responsive=True, auth_method="jwt", roles=["admin", "corretor"],
        ),
        conversation_rounds=4,
        confidence_score=0.92,
    )

@pytest.fixture
def context_with_plan(sample_plan: ProjectPlan) -> ConversationContext:
    ctx = ConversationContext()
    ctx.project_plan = sample_plan
    return ctx
