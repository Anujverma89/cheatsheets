from fastapi import Request
import logging
import time
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger("jivem.auth")


class TimeLogger(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.perf_counter()
        response = await call_next(request)
        end = time.perf_counter()
        execution_time = end - start
        logger.info("Request successfull", extra={"exec_time": execution_time,"url":str(request.url)})
        return response
