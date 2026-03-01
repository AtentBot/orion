"""Middleware de logging."""
import time, structlog
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response
logger = structlog.get_logger()

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        start = time.time()
        response = await call_next(request)
        logger.info("request", method=request.method, path=str(request.url.path),
                     status=response.status_code, duration=round(time.time()-start, 3))
        return response
