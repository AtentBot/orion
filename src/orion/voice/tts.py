"""Text-to-Speech via ElevenLabs API."""
import httpx, structlog
from orion.settings import get_settings
logger = structlog.get_logger()
settings = get_settings()

async def synthesize_speech(text: str) -> bytes:
    try:
        async with httpx.AsyncClient(timeout=30.0) as c:
            r = await c.post(f"https://api.elevenlabs.io/v1/text-to-speech/{settings.elevenlabs_voice_id}",
                headers={"xi-api-key": settings.elevenlabs_api_key.get_secret_value()},
                json={"text": text, "model_id": "eleven_multilingual_v2",
                      "voice_settings": {"stability": 0.65, "similarity_boost": 0.75, "style": 0.35, "use_speaker_boost": True}})
            r.raise_for_status()
            return r.content
    except Exception as e:
        logger.error("tts_failed", error=str(e))
        return b""
