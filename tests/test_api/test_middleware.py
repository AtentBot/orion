"""Testes dos middlewares de erro e logging."""
from __future__ import annotations

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from orion.api.middleware.errors import generic_error_handler, orion_error_handler
from orion.exceptions import OrionError


@pytest.fixture
def app_with_handlers() -> FastAPI:
    """App com error handlers registrados para teste."""
    app = FastAPI()

    app.add_exception_handler(OrionError, orion_error_handler)
    app.add_exception_handler(Exception, generic_error_handler)

    @app.get("/raise-orion")
    async def raise_orion():
        raise OrionError("Falha de teste", agent="GUARDIAN")

    @app.get("/raise-generic")
    async def raise_generic():
        raise ValueError("Erro genérico")

    return app


def test_orion_error_returns_400(app_with_handlers: FastAPI) -> None:
    """Testa que OrionError retorna 400 com detalhes do agente."""
    client = TestClient(app_with_handlers, raise_server_exceptions=False)
    resp = client.get("/raise-orion")
    assert resp.status_code == 400
    data = resp.json()
    assert "error" in data
    assert data["agent"] == "GUARDIAN"


def test_generic_error_returns_500(app_with_handlers: FastAPI) -> None:
    """Testa que exceções genéricas retornam 500."""
    client = TestClient(app_with_handlers, raise_server_exceptions=False)
    resp = client.get("/raise-generic")
    assert resp.status_code == 500
    data = resp.json()
    assert data["error"] == "Erro interno"
