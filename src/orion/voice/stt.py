"""Speech-to-Text via OpenAI Whisper API."""
import httpx, structlog
from orion.models import TranscriptionResult
from orion.settings import get_settings
logger = structlog.get_logger()
settings = get_settings()

async def transcribe_audio(audio_bytes: bytes, language: str = "pt") -> TranscriptionResult:
    try:
        async with httpx.AsyncClient(timeout=30.0) as c:
            r = await c.post("https://api.openai.com/v1/audio/transcriptions",
                headers={"Authorization": f"Bearer {settings.openai_api_key.get_secret_value()}"},
                files={"file": ("audio.webm", audio_bytes, "audio/webm")},
                data={"model": "whisper-1", "language": language})
            r.raise_for_status()
            return TranscriptionResult(text=r.json()["text"], language=language)
    except Exception as e:
        logger.error("stt_failed", error=str(e))
        return TranscriptionResult(text="", language=language)
