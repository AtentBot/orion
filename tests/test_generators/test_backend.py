"""Testes do gerador backend FastAPI."""
from __future__ import annotations

import pytest

from orion.generators.backend import generate_backend_files
from orion.models import GeneratedFile, ProjectPlan
from tests.factories import make_project_plan


@pytest.fixture
def plan() -> ProjectPlan:
    return make_project_plan()


def test_generates_backend_files(plan: ProjectPlan) -> None:
    """Verifica que gera os arquivos base do backend."""
    files = generate_backend_files(plan)
    paths = [f.path for f in files]

    assert "backend/src/__init__.py" in paths
    assert "backend/src/config.py" in paths
    assert "backend/src/auth.py" in paths
    assert "backend/src/main.py" in paths
    assert "backend/requirements.txt" in paths
    assert "backend/src/routers/auth.py" in paths


def test_generates_entity_schemas(plan: ProjectPlan) -> None:
    """Verifica que gera schemas para cada entidade."""
    files = generate_backend_files(plan)
    paths = [f.path for f in files]

    assert "backend/src/schemas/lead.py" in paths
    assert "backend/src/schemas/imovel.py" in paths
    assert "backend/src/schemas/corretor.py" in paths


def test_generates_entity_routers(plan: ProjectPlan) -> None:
    """Verifica que gera routers CRUD para cada entidade."""
    files = generate_backend_files(plan)
    paths = [f.path for f in files]

    assert "backend/src/routers/lead.py" in paths
    assert "backend/src/routers/imovel.py" in paths
    assert "backend/src/routers/corretor.py" in paths


def test_auth_contains_jwt(plan: ProjectPlan) -> None:
    """Verifica que auth.py contém JWT e bcrypt."""
    files = generate_backend_files(plan)
    auth = next(f for f in files if f.path == "backend/src/auth.py")
    assert "jwt" in auth.content.lower()
    assert "bcrypt" in auth.content.lower()
    assert "12" in auth.content  # bcrypt rounds


def test_main_includes_entity_routers(plan: ProjectPlan) -> None:
    """Verifica que main.py inclui routers de todas as entidades."""
    files = generate_backend_files(plan)
    main = next(f for f in files if f.path == "backend/src/main.py")
    assert "lead" in main.content.lower()
    assert "imovel" in main.content.lower()
    assert "corretor" in main.content.lower()


def test_all_files_are_generated_file(plan: ProjectPlan) -> None:
    """Verifica que todos os resultados são GeneratedFile."""
    files = generate_backend_files(plan)
    for f in files:
        assert isinstance(f, GeneratedFile)
        assert f.path
        assert isinstance(f.content, str)
