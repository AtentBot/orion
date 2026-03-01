"""Cliente Jira REST API v3."""
from typing import Protocol
import httpx, structlog
from orion.settings import get_settings
logger = structlog.get_logger()
settings = get_settings()

class JiraClientProtocol(Protocol):
    async def create_issue(self, fields: dict) -> dict: ...
    async def transition(self, key: str, tid: str) -> None: ...
    async def search(self, jql: str) -> list[dict]: ...

class JiraClient:
    def __init__(self) -> None:
        self._url = str(settings.jira_base_url).rstrip("/")
        self._auth = (settings.jira_email, settings.jira_api_token.get_secret_value())

    async def create_issue(self, fields: dict) -> dict:
        async with httpx.AsyncClient(timeout=30.0) as c:
            r = await c.post(f"{self._url}/rest/api/3/issue", json={"fields": fields}, auth=self._auth)
            r.raise_for_status(); return r.json()

    async def transition(self, key: str, tid: str) -> None:
        async with httpx.AsyncClient(timeout=30.0) as c:
            await c.post(f"{self._url}/rest/api/3/issue/{key}/transitions",
                         json={"transition": {"id": tid}}, auth=self._auth)

    async def search(self, jql: str) -> list[dict]:
        async with httpx.AsyncClient(timeout=30.0) as c:
            r = await c.get(f"{self._url}/rest/api/3/search", params={"jql": jql}, auth=self._auth)
            r.raise_for_status(); return r.json().get("issues", [])
