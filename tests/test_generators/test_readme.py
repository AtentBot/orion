"""Testes do gerador README."""
from __future__ import annotations

import pytest

from orion.generators.readme import generate_readme
from orion.models import GeneratedFile, ProjectPlan
from tests.factories import make_project_plan


@pytest.fixture
def plan() -> ProjectPlan:
    return make_project_plan()


def test_generates_readme(plan: ProjectPlan) -> None:
    """Verifica que gera README.md."""
    result = generate_readme(plan)
    assert isinstance(result, GeneratedFile)
    assert result.path == "README.md"


def test_readme_contains_project_name(plan: ProjectPlan) -> None:
    """Verifica que README contém o nome do projeto."""
    result = generate_readme(plan)
    assert plan.display_name in result.content


def test_readme_contains_entities(plan: ProjectPlan) -> None:
    """Verifica que README lista as entidades."""
    result = generate_readme(plan)
    assert "Lead" in result.content
    assert "Imovel" in result.content
    assert "Corretor" in result.content


def test_readme_contains_endpoints(plan: ProjectPlan) -> None:
    """Verifica que README lista endpoints CRUD."""
    result = generate_readme(plan)
    assert "/api/auth/login" in result.content
    assert "/api/auth/register" in result.content


def test_readme_contains_stack(plan: ProjectPlan) -> None:
    """Verifica que README menciona a stack tecnológica."""
    result = generate_readme(plan)
    assert "FastAPI" in result.content
    assert "React" in result.content
    assert "PostgreSQL" in result.content


def test_readme_has_orion_signature(plan: ProjectPlan) -> None:
    """Verifica assinatura do ORION no README."""
    result = generate_readme(plan)
    assert "ORION" in result.content
