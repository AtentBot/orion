"""WebSocket handler para voz em tempo real."""
import structlog
from fastapi import WebSocket, WebSocketDisconnect
from orion.voice.manager import VoiceManager
logger = structlog.get_logger()

class VoiceWebSocket:
    def __init__(self, vm: VoiceManager) -> None:
        self.voice = vm
        self.connections: list[WebSocket] = []

    async def handle(self, ws: WebSocket) -> None:
        await ws.accept()
        self.connections.append(ws)
        try:
            while True:
                audio = await ws.receive_bytes()
                text = await self.voice.transcribe(audio)
                if text:
                    await ws.send_json({"type": "transcription", "text": text})
        except WebSocketDisconnect:
            self.connections.remove(ws)

    async def broadcast(self, audio: bytes) -> None:
        for ws in self.connections:
            try: await ws.send_bytes(audio)
            except Exception: pass
