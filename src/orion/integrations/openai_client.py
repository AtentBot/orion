"""Cliente OpenAI GPT-4o."""
import httpx, structlog
from tenacity import retry, stop_after_attempt, wait_exponential
from orion.settings import get_settings
logger = structlog.get_logger()
settings = get_settings()

class OpenAIClient:
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=2, max=10), reraise=True)
    async def chat(self, messages: list[dict[str, str]], temperature: float = 0.7) -> str:
        async with httpx.AsyncClient(timeout=60.0) as c:
            r = await c.post("https://api.openai.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {settings.openai_api_key.get_secret_value()}"},
                json={"model": settings.openai_model, "messages": messages,
                      "temperature": temperature, "max_tokens": settings.openai_max_tokens})
            r.raise_for_status()
            return r.json()["choices"][0]["message"]["content"]
