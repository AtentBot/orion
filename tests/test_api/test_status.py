"""Testes dos endpoints /api/status, /api/process, /api/progress, /api/events."""
from __future__ import annotations

import pytest
from httpx import ASGITransport, AsyncClient

from orion.api.app import create_app


@pytest.fixture
async def client():
    """AsyncClient para testes de API."""
    app = create_app()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as c:
        yield c


@pytest.mark.asyncio
async def test_get_status(client: AsyncClient) -> None:
    """Testa GET /api/status retorna estado do orquestrador."""
    resp = await client.get("/api/status")
    assert resp.status_code == 200
    data = resp.json()
    assert "state" in data
    assert data["state"] == "idle"
    assert "has_plan" in data


@pytest.mark.asyncio
async def test_progress(client: AsyncClient) -> None:
    """Testa GET /api/progress retorna progresso."""
    resp = await client.get("/api/progress")
    assert resp.status_code == 200
    data = resp.json()
    assert "project_name" in data
    assert "metrics" in data


@pytest.mark.asyncio
async def test_events_empty(client: AsyncClient) -> None:
    """Testa GET /api/events retorna lista vazia inicialmente."""
    resp = await client.get("/api/events")
    assert resp.status_code == 200
    data = resp.json()
    assert "events" in data
    assert isinstance(data["events"], list)
