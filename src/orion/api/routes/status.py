"""Status e processamento de texto."""
from fastapi import APIRouter, Request
from pydantic import BaseModel
router = APIRouter()

class TextInput(BaseModel):
    text: str

@router.get("/status")
async def get_status(request: Request):
    return request.app.state.orchestrator.get_state()

@router.post("/process")
async def process_text(data: TextInput, request: Request):
    orc = request.app.state.orchestrator
    response = await orc.process_text(data.text)
    return {"response": response, "state": orc.get_state()}

@router.get("/progress")
async def progress(request: Request):
    orc = request.app.state.orchestrator
    return orc.watcher.get_report(orc.context).model_dump()

@router.get("/events")
async def events(request: Request):
    return {"events": request.app.state.orchestrator.event_bus.get_history()}
