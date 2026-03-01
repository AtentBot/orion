"""Testes do JiraClient."""
from __future__ import annotations

from unittest.mock import AsyncMock, MagicMock, patch

import httpx
import pytest


@pytest.fixture
def mock_issue_response() -> MagicMock:
    """Resposta mock de criação de issue."""
    resp = MagicMock()
    resp.status_code = 201
    resp.raise_for_status = MagicMock()
    resp.json.return_value = {"id": "10001", "key": "ORION-1", "self": "https://example.atlassian.net/rest/api/3/issue/10001"}
    return resp


@pytest.fixture
def mock_search_response() -> MagicMock:
    """Resposta mock de busca JQL."""
    resp = MagicMock()
    resp.status_code = 200
    resp.raise_for_status = MagicMock()
    resp.json.return_value = {
        "issues": [
            {"id": "10001", "key": "ORION-1", "fields": {"summary": "Task 1"}},
            {"id": "10002", "key": "ORION-2", "fields": {"summary": "Task 2"}},
        ]
    }
    return resp


@pytest.mark.asyncio
async def test_create_issue(mock_issue_response: MagicMock) -> None:
    """Testa criação de issue no Jira."""
    with patch("orion.integrations.jira_client.settings") as mock_settings, \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_settings.jira_base_url = "https://example.atlassian.net"
        mock_settings.jira_email = "user@example.com"
        mock_settings.jira_api_token.get_secret_value.return_value = "jira-token"

        mock_client = AsyncMock()
        mock_client.post.return_value = mock_issue_response
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.integrations.jira_client import JiraClient

        client = JiraClient()
        fields = {"project": {"key": "ORION"}, "summary": "Nova task", "issuetype": {"name": "Task"}}
        result = await client.create_issue(fields)

        assert result["key"] == "ORION-1"
        mock_client.post.assert_awaited_once()


@pytest.mark.asyncio
async def test_search(mock_search_response: MagicMock) -> None:
    """Testa busca JQL no Jira."""
    with patch("orion.integrations.jira_client.settings") as mock_settings, \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_settings.jira_base_url = "https://example.atlassian.net"
        mock_settings.jira_email = "user@example.com"
        mock_settings.jira_api_token.get_secret_value.return_value = "jira-token"

        mock_client = AsyncMock()
        mock_client.get.return_value = mock_search_response
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.integrations.jira_client import JiraClient

        client = JiraClient()
        result = await client.search("project = ORION")

        assert len(result) == 2
        assert result[0]["key"] == "ORION-1"


@pytest.mark.asyncio
async def test_transition() -> None:
    """Testa transição de status no Jira."""
    with patch("orion.integrations.jira_client.settings") as mock_settings, \
         patch("httpx.AsyncClient") as mock_client_cls:
        mock_settings.jira_base_url = "https://example.atlassian.net"
        mock_settings.jira_email = "user@example.com"
        mock_settings.jira_api_token.get_secret_value.return_value = "jira-token"

        mock_resp = MagicMock()
        mock_resp.status_code = 204

        mock_client = AsyncMock()
        mock_client.post.return_value = mock_resp
        mock_client.__aenter__ = AsyncMock(return_value=mock_client)
        mock_client.__aexit__ = AsyncMock(return_value=False)
        mock_client_cls.return_value = mock_client

        from orion.integrations.jira_client import JiraClient

        client = JiraClient()
        await client.transition("ORION-1", "31")

        call_kwargs = mock_client.post.call_args
        payload = call_kwargs.kwargs.get("json") or call_kwargs[1].get("json")
        assert payload["transition"]["id"] == "31"


def test_protocol_compliance() -> None:
    """Verifica que JiraClient implementa JiraClientProtocol."""
    from orion.integrations.jira_client import JiraClient, JiraClientProtocol

    assert hasattr(JiraClient, "create_issue")
    assert hasattr(JiraClient, "transition")
    assert hasattr(JiraClient, "search")
