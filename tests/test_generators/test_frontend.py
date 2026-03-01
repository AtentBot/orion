"""Testes do gerador frontend React."""
from __future__ import annotations

import pytest

from orion.generators.frontend import generate_frontend_files
from orion.models import ProjectPlan
from tests.factories import make_project_plan


@pytest.fixture
def plan() -> ProjectPlan:
    return make_project_plan()


def test_generates_frontend_files(plan: ProjectPlan) -> None:
    """Verifica que gera os arquivos base do frontend."""
    files = generate_frontend_files(plan)
    paths = [f.path for f in files]

    assert "frontend/package.json" in paths
    assert "frontend/vite.config.ts" in paths
    assert "frontend/index.html" in paths
    assert "frontend/src/main.tsx" in paths
    assert "frontend/src/App.tsx" in paths
    assert "frontend/src/services/api.ts" in paths
    assert "frontend/src/services/auth.ts" in paths
    assert "frontend/src/pages/LoginPage.tsx" in paths
    assert "frontend/src/components/Layout.tsx" in paths
    assert "frontend/Dockerfile" in paths


def test_generates_entity_pages(plan: ProjectPlan) -> None:
    """Verifica que gera página para cada entidade."""
    files = generate_frontend_files(plan)
    paths = [f.path for f in files]

    assert "frontend/src/pages/LeadPage.tsx" in paths
    assert "frontend/src/pages/ImovelPage.tsx" in paths
    assert "frontend/src/pages/CorretorPage.tsx" in paths


def test_package_json_has_react(plan: ProjectPlan) -> None:
    """Verifica que package.json inclui React e dependências."""
    files = generate_frontend_files(plan)
    pkg = next(f for f in files if f.path == "frontend/package.json")
    assert "react" in pkg.content
    assert "tailwindcss" in pkg.content
    assert "vite" in pkg.content
    assert "typescript" in pkg.content


def test_api_service_has_interceptor(plan: ProjectPlan) -> None:
    """Verifica que api.ts configura interceptor JWT."""
    files = generate_frontend_files(plan)
    api = next(f for f in files if f.path == "frontend/src/services/api.ts")
    assert "Authorization" in api.content
    assert "Bearer" in api.content
    assert "interceptors" in api.content


def test_app_has_routes(plan: ProjectPlan) -> None:
    """Verifica que App.tsx contém rotas para entidades."""
    files = generate_frontend_files(plan)
    app = next(f for f in files if f.path == "frontend/src/App.tsx")
    assert "Route" in app.content
    assert "Lead" in app.content
