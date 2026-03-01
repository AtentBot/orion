"""Cliente GitHub REST API."""
import base64, httpx, structlog
from orion.settings import get_settings
logger = structlog.get_logger()
settings = get_settings()

class GitHubClient:
    def __init__(self) -> None:
        self._url = "https://api.github.com"
        self._h = {"Authorization": f"token {settings.github_token.get_secret_value()}", "Accept": "application/vnd.github.v3+json"}

    async def create_repo(self, name: str, desc: str = "", private: bool = True) -> dict:
        async with httpx.AsyncClient(timeout=30.0) as c:
            r = await c.post(f"{self._url}/user/repos", headers=self._h,
                             json={"name": name, "description": desc, "private": private, "auto_init": True})
            r.raise_for_status(); return r.json()

    async def push_file(self, repo: str, path: str, content: str, msg: str) -> dict:
        async with httpx.AsyncClient(timeout=30.0) as c:
            r = await c.put(f"{self._url}/repos/{settings.github_owner}/{repo}/contents/{path}",
                            headers=self._h, json={"message": msg, "content": base64.b64encode(content.encode()).decode()})
            r.raise_for_status(); return r.json()
