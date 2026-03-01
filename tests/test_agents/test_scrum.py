"""Testes do SCRUM."""
import pytest
from orion.agents.scrum import ScrumAgent
from orion.events import EventBus

@pytest.fixture
def scrum():
    return ScrumAgent(EventBus())

@pytest.mark.asyncio
async def test_decompose_plan(scrum, context_with_plan):
    result = await scrum.process("", context_with_plan)
    assert len(result.epics) > 0
    assert result.total_stories > 0
    assert result.total_subtasks > 0
    assert result.total_story_points > 0
    for epic in result.epics:
        for story in epic.stories:
            assert 1 <= story.story_points <= 8
            assert len(story.sub_tasks) == 4
            assert all(st.estimated_hours <= 4.0 for st in story.sub_tasks)
