"""Fixtures globais de teste."""
from __future__ import annotations

from unittest.mock import AsyncMock

import pytest

from orion.events import EventBus
from orion.models import ConversationContext, ProjectPlan
from tests.factories import make_conversation_context, make_project_plan


@pytest.fixture
def event_bus() -> EventBus:
    """EventBus limpo para cada teste."""
    return EventBus()


@pytest.fixture
def sample_plan() -> ProjectPlan:
    """ProjectPlan completo para testes — CRM Imobiliária."""
    return make_project_plan()


@pytest.fixture
def context_with_plan(sample_plan: ProjectPlan) -> ConversationContext:
    """ConversationContext com plano populado."""
    return make_conversation_context(project_plan=sample_plan)


@pytest.fixture
def empty_context() -> ConversationContext:
    """ConversationContext vazio."""
    return make_conversation_context()


@pytest.fixture
def mock_openai_client() -> AsyncMock:
    """Mock do OpenAIClient."""
    mock = AsyncMock()
    mock.chat.return_value = '{"needs_more_info": true, "question": "Qual o objetivo?", "round": 1}'
    return mock


@pytest.fixture
def mock_github_client() -> AsyncMock:
    """Mock do GitHubClient."""
    mock = AsyncMock()
    mock.create_repo.return_value = {
        "html_url": "https://github.com/orion-user/test-project",
        "full_name": "orion-user/test-project",
    }
    mock.push_file.return_value = {"content": {"sha": "abc123"}}
    return mock


@pytest.fixture
def mock_docker_client() -> AsyncMock:
    """Mock do DockerClient."""
    mock = AsyncMock()
    mock.build.return_value = True
    mock.compose_up.return_value = True
    mock.health_check.return_value = True
    return mock


@pytest.fixture
def mock_jira_client() -> AsyncMock:
    """Mock do JiraClient."""
    mock = AsyncMock()
    mock.create_issue.return_value = {"id": "10001", "key": "ORION-1"}
    mock.search.return_value = []
    return mock


@pytest.fixture
def mock_voice_manager() -> AsyncMock:
    """Mock do VoiceManager."""
    mock = AsyncMock()
    mock.transcribe.return_value = "Quero um sistema de CRM"
    mock.speak.return_value = b"audio_bytes"
    mock.listen_for_confirmation.return_value = True
    return mock
