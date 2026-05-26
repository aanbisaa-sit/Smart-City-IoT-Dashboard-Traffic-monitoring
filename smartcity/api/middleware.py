"""Request logging middleware."""
import time, structlog
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
logger = structlog.get_logger()

class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.time()
        response = await call_next(request)
        logger.info("request", method=request.method, path=request.url.path, status=response.status_code, ms=round((time.time()-start)*1000,2))
        return response
