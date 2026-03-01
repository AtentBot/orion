"""VoiceManager — coordena STT + TTS."""
import structlog
from orion.voice.stt import transcribe_audio
from orion.voice.tts import synthesize_speech
logger = structlog.get_logger()

class VoiceManager:
    async def transcribe(self, audio: bytes) -> str:
        result = await transcribe_audio(audio)
        logger.info("transcribed", length=len(result.text))
        return result.text

    async def speak(self, text: str) -> bytes:
        logger.info("speaking", length=len(text))
        return await synthesize_speech(text)

    async def listen_for_confirmation(self) -> bool:
        return True
