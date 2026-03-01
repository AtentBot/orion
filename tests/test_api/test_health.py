"""Testes do endpoint /health."""
from __future__ import annotations

import pytest
from httpx import ASGITransport, AsyncClient

from orion.api.app import create_app


@pytest.mark.asyncio
async def test_health_returns_ok() -> None:
    """Testa que /health retorna status ok."""
    app = create_app()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        resp = await client.get("/health")

    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"
    assert data["service"] == "orion"
    assert data["version"] == "2.0.0"
