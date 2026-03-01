"""Popular Jira com dados de teste."""
import asyncio
import httpx
import os

async def seed():
    url = os.getenv("JIRA_BASE_URL", "https://example.atlassian.net")
    email = os.getenv("JIRA_EMAIL", "")
    token = os.getenv("JIRA_API_TOKEN", "")
    key = os.getenv("JIRA_PROJECT_KEY", "ORION")

    if not all([email, token]):
        print("Configure JIRA_EMAIL e JIRA_API_TOKEN no .env")
        return

    async with httpx.AsyncClient(timeout=30.0) as c:
        r = await c.post(f"{url}/rest/api/3/issue",
            auth=(email, token),
            json={"fields": {
                "project": {"key": key},
                "summary": "[ORION] Seed de teste",
                "issuetype": {"name": "Task"},
                "labels": ["ai-generated", "seed"],
            }})
        if r.status_code in (200, 201):
            print(f"✅ Issue criada: {r.json().get('key')}")
        else:
            print(f"❌ Erro: {r.status_code} - {r.text}")

if __name__ == "__main__":
    asyncio.run(seed())
