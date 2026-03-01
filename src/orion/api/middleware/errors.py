"""Global error handler."""
from fastapi import Request
from fastapi.responses import JSONResponse
from orion.exceptions import OrionError
import structlog
logger = structlog.get_logger()

async def orion_error_handler(request: Request, exc: OrionError) -> JSONResponse:
    logger.error("orion_error", agent=exc.agent, msg=str(exc))
    return JSONResponse(status_code=400, content={"error": str(exc), "agent": exc.agent})

async def generic_error_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.error("unhandled", error=str(exc))
    return JSONResponse(status_code=500, content={"error": "Erro interno"})
