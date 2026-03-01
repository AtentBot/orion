"""WebSocket de voz + upload áudio."""
from fastapi import APIRouter, Request, WebSocket, UploadFile, File
from orion.voice.websocket import VoiceWebSocket
from orion.voice.manager import VoiceManager
router = APIRouter()

@router.websocket("/ws/voice")
async def ws_voice(websocket: WebSocket):
    await VoiceWebSocket(VoiceManager()).handle(websocket)

@router.post("/voice/transcribe")
async def transcribe(file: UploadFile = File(...), request: Request = None):
    audio = await file.read()
    text = await request.app.state.orchestrator.voice.transcribe(audio)
    return {"text": text}

@router.post("/voice/process")
async def process_voice(file: UploadFile = File(...), request: Request = None):
    audio = await file.read()
    orc = request.app.state.orchestrator
    response = await orc.process_voice(audio)
    return {"response": response, "state": orc.get_state()}
