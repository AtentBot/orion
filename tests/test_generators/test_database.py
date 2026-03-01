"""Testes do gerador de database SQLAlchemy."""
from __future__ import annotations

import pytest

from orion.generators.database import generate_database_files
from orion.models import ProjectPlan
from tests.factories import make_project_plan


@pytest.fixture
def plan() -> ProjectPlan:
    return make_project_plan()


def test_generates_database_files(plan: ProjectPlan) -> None:
    """Verifica que gera os 3 arquivos de database."""
    files = generate_database_files(plan)
    paths = [f.path for f in files]

    assert len(files) == 3
    assert "backend/src/database.py" in paths
    assert "backend/src/models.py" in paths
    assert "backend/scripts/seed.py" in paths


def test_database_config_async(plan: ProjectPlan) -> None:
    """Verifica que database.py usa async."""
    files = generate_database_files(plan)
    db = next(f for f in files if f.path == "backend/src/database.py")
    assert "AsyncSession" in db.content
    assert "create_async_engine" in db.content
    assert "async_sessionmaker" in db.content


def test_models_has_entities(plan: ProjectPlan) -> None:
    """Verifica que models.py contém classes para cada entidade."""
    files = generate_database_files(plan)
    models = next(f for f in files if f.path == "backend/src/models.py")
    assert "class Lead(Base):" in models.content
    assert "class Imovel(Base):" in models.content
    assert "class Corretor(Base):" in models.content
    assert "class User(Base):" in models.content


def test_models_have_timestamps(plan: ProjectPlan) -> None:
    """Verifica que models possuem created_at e updated_at."""
    files = generate_database_files(plan)
    models = next(f for f in files if f.path == "backend/src/models.py")
    assert "created_at" in models.content
    assert "updated_at" in models.content


def test_models_uuid_primary_key(plan: ProjectPlan) -> None:
    """Verifica que models usam UUID como primary key."""
    files = generate_database_files(plan)
    models = next(f for f in files if f.path == "backend/src/models.py")
    assert "uuid4" in models.content
    assert "primary_key=True" in models.content


def test_seed_creates_admin(plan: ProjectPlan) -> None:
    """Verifica que seed.py cria um usuário admin."""
    files = generate_database_files(plan)
    seed = next(f for f in files if f.path == "backend/scripts/seed.py")
    assert "admin" in seed.content.lower()
    assert plan.project_name in seed.content
