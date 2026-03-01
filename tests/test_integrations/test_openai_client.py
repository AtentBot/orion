"""Testes do OpenAIClient."""
from __future__ import annotations

from unittest.mock import AsyncMock, MagicMock, patch

import httpx
import pytest


@pytest.fixture
def mock_response() -> MagicMock:
    """Resposta mock da OpenAI API."""
    resp = MagicMock()
    resp.status_code = 200
    resp.raise_for_status = MagicMock()
    resp.json.return_value = {
        "choices": [{"message": {"content": "Resposta do GPT"}}]
    }
    return resp


@pytest.fixture
def mock_response_error() -> MagicMock:
    """Resposta mock de erro 500."""
    resp = MagicMock()
    resp.status_code = 500
    resp.raise_for_status.side_effect = httpx.HTTPStatusError(
        "Server Error", request=MagicMock(), response=resp
    )
    return resp


@pytest.mark.asyncio
async def test_chat_success(mock_response: MagicMock) -> None:
    """Testa chamada bem-sucedida ao GPT-4o."""
    with patch("orion.integrations.openai_client.settings"), \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_client = AsyncMock()
        mock_client.post.return_value = mock_response
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.integrations.openai_client import OpenAIClient

        client = OpenAIClient()
        # Desabilitar retry para testes rápidos
        result = await client.chat.__wrapped__(
            client, [{"role": "user", "content": "Olá"}]
        )
        assert result == "Resposta do GPT"
        mock_client.post.assert_awaited_once()


@pytest.mark.asyncio
async def test_chat_uses_messages(mock_response: MagicMock) -> None:
    """Verifica que as mensagens são enviadas no payload."""
    with patch("orion.integrations.openai_client.settings"), \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_client = AsyncMock()
        mock_client.post.return_value = mock_response
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.integrations.openai_client import OpenAIClient

        client = OpenAIClient()
        msgs = [{"role": "system", "content": "Você é o ANALYST"}, {"role": "user", "content": "CRM"}]
        await client.chat.__wrapped__(client, msgs, temperature=0.5)

        call_kwargs = mock_client.post.call_args
        payload = call_kwargs.kwargs.get("json") or call_kwargs[1].get("json")
        assert payload["messages"] == msgs
        assert payload["temperature"] == 0.5
