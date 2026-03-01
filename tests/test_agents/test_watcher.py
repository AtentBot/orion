"""Testes do WATCHER."""
import pytest
from orion.agents.watcher import WatcherAgent
from orion.events import EventBus
from orion.models import ConversationContext

@pytest.fixture
def watcher():
    return WatcherAgent(EventBus())

def test_status_detection(watcher):
    assert watcher.is_status_question("como está o projeto?") is True
    assert watcher.is_status_question("quantas faltam?") is True
    assert watcher.is_status_question("crie um CRUD") is False

def test_update_metrics(watcher):
    watcher.update_metrics(total=20, done=15, blocked=1)
    report = watcher.get_report(ConversationContext())
    assert report.metrics.total_tasks == 20
    assert report.metrics.done == 15
    assert report.metrics.blocked == 1
    assert report.metrics.percentage == 75.0
