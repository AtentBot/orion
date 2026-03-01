"""Testes do gerador Docker."""
from __future__ import annotations

import pytest

from orion.generators.docker import generate_docker_files
from orion.models import ProjectPlan
from tests.factories import make_project_plan


@pytest.fixture
def plan() -> ProjectPlan:
    return make_project_plan()


def test_generates_docker_files(plan: ProjectPlan) -> None:
    """Verifica que gera Dockerfile, docker-compose e .dockerignore."""
    files = generate_docker_files(plan)
    paths = [f.path for f in files]

    assert len(files) == 3
    assert "backend/Dockerfile" in paths
    assert "docker-compose.yml" in paths
    assert "backend/.dockerignore" in paths


def test_dockerfile_python312(plan: ProjectPlan) -> None:
    """Verifica que Dockerfile usa Python 3.12."""
    files = generate_docker_files(plan)
    dockerfile = next(f for f in files if f.path == "backend/Dockerfile")
    assert "python:3.12" in dockerfile.content


def test_compose_has_postgres(plan: ProjectPlan) -> None:
    """Verifica que docker-compose inclui PostgreSQL 16."""
    files = generate_docker_files(plan)
    compose = next(f for f in files if f.path == "docker-compose.yml")
    assert "postgres:16" in compose.content
    assert "5432" in compose.content


def test_compose_has_services(plan: ProjectPlan) -> None:
    """Verifica que docker-compose tem db, backend e frontend."""
    files = generate_docker_files(plan)
    compose = next(f for f in files if f.path == "docker-compose.yml")
    assert "db:" in compose.content
    assert "backend:" in compose.content
    assert "frontend:" in compose.content


def test_dockerfile_has_healthcheck(plan: ProjectPlan) -> None:
    """Verifica que Dockerfile inclui HEALTHCHECK."""
    files = generate_docker_files(plan)
    dockerfile = next(f for f in files if f.path == "backend/Dockerfile")
    assert "HEALTHCHECK" in dockerfile.content
