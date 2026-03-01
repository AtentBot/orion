"""FastAPI application factory do ORION."""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from orion.api.routes.voice import router as voice_router
from orion.api.routes.status import router as status_router
from orion.api.routes.health import router as health_router
from orion.core.orchestrator import Orchestrator

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.orchestrator = Orchestrator()
    yield

def create_app() -> FastAPI:
    app = FastAPI(title="ORION — AI Voice Agent", version="2.0.0", lifespan=lifespan)
    app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
    app.include_router(health_router)
    app.include_router(status_router, prefix="/api")
    app.include_router(voice_router, prefix="/api")
    return app
