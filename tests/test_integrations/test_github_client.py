"""Testes do GitHubClient."""
from __future__ import annotations

import base64
from unittest.mock import AsyncMock, MagicMock, patch

import httpx
import pytest


@pytest.fixture
def mock_repo_response() -> MagicMock:
    """Resposta mock de criação de repo."""
    resp = MagicMock()
    resp.status_code = 201
    resp.raise_for_status = MagicMock()
    resp.json.return_value = {
        "html_url": "https://github.com/orion-user/test-project",
        "full_name": "orion-user/test-project",
    }
    return resp


@pytest.fixture
def mock_push_response() -> MagicMock:
    """Resposta mock de push de arquivo."""
    resp = MagicMock()
    resp.status_code = 201
    resp.raise_for_status = MagicMock()
    resp.json.return_value = {"content": {"sha": "abc123def456"}}
    return resp


@pytest.mark.asyncio
async def test_create_repo(mock_repo_response: MagicMock) -> None:
    """Testa criação de repositório no GitHub."""
    with patch("orion.integrations.github_client.settings") as mock_settings, \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_settings.github_token.get_secret_value.return_value = "ghp_test"
        mock_settings.github_owner = "orion-user"

        mock_client = AsyncMock()
        mock_client.post.return_value = mock_repo_response
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.integrations.github_client import GitHubClient

        client = GitHubClient()
        result = await client.create_repo("test-project", "Test", private=True)

        assert result["html_url"] == "https://github.com/orion-user/test-project"
        mock_client.post.assert_awaited_once()
        call_kwargs = mock_client.post.call_args
        payload = call_kwargs.kwargs.get("json") or call_kwargs[1].get("json")
        assert payload["name"] == "test-project"
        assert payload["private"] is True


@pytest.mark.asyncio
async def test_push_file(mock_push_response: MagicMock) -> None:
    """Testa push de arquivo para o repositório."""
    with patch("orion.integrations.github_client.settings") as mock_settings, \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_settings.github_token.get_secret_value.return_value = "ghp_test"
        mock_settings.github_owner = "orion-user"

        mock_client = AsyncMock()
        mock_client.put.return_value = mock_push_response
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.integrations.github_client import GitHubClient

        client = GitHubClient()
        result = await client.push_file("test-repo", "src/main.py", "print('hello')", "feat: add main")

        assert result["content"]["sha"] == "abc123def456"
        call_kwargs = mock_client.put.call_args
        payload = call_kwargs.kwargs.get("json") or call_kwargs[1].get("json")
        assert payload["message"] == "feat: add main"
        expected_b64 = base64.b64encode(b"print('hello')").decode()
        assert payload["content"] == expected_b64


@pytest.mark.asyncio
async def test_create_repo_http_error() -> None:
    """Testa propagação de erro HTTP na criação de repo."""
    with patch("orion.integrations.github_client.settings") as mock_settings, \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_settings.github_token.get_secret_value.return_value = "ghp_test"

        mock_resp = MagicMock()
        mock_resp.status_code = 403
        mock_resp.raise_for_status.side_effect = httpx.HTTPStatusError(
            "Forbidden", request=MagicMock(), response=mock_resp
        )

        mock_client = AsyncMock()
        mock_client.post.return_value = mock_resp
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.integrations.github_client import GitHubClient

        client = GitHubClient()
        with pytest.raises(httpx.HTTPStatusError):
            await client.create_repo("test", "desc")
