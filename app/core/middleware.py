"""
Custom middleware: request-ID correlation and basic per-client rate limiting.

CORS is configured directly on the FastAPI app in main.py (via Starlette's
CORSMiddleware) rather than here, since it needs no custom logic — this file
is for the middleware that IS custom to this project.
"""

from __future__ import annotations

import time
import uuid

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response


class RequestIdMiddleware(BaseHTTPMiddleware):
    """
    Attaches a unique request_id to every request/response for log correlation
    and support debugging (matches the `request_id` field in the error envelope
    defined in the API spec).
    """

    async def dispatch(self, request: Request, call_next) -> Response:
        request_id = request.headers.get("X-Request-Id", str(uuid.uuid4()))
        request.state.request_id = request_id

        response = await call_next(request)
        response.headers["X-Request-Id"] = request_id
        return response


class TimingMiddleware(BaseHTTPMiddleware):
    """
    Adds a Server-Timing header and feeds request latency to the metrics/logging
    layer. Kept separate from RequestIdMiddleware for single-responsibility.
    """

    async def dispatch(self, request: Request, call_next) -> Response:
        start = time.perf_counter()
        response = await call_next(request)
        duration_ms = (time.perf_counter() - start) * 1000
        response.headers["X-Response-Time-Ms"] = f"{duration_ms:.2f}"
        return response


class RateLimitMiddleware(BaseHTTPMiddleware):
    """
    Skeleton for per-client rate limiting. The actual token-bucket
    implementation (backed by Redis, per the architecture design) is deferred
    to the implementation phase that wires up Redis — this class defines the
    integration point so main.py's middleware stack doesn't change later.
    """

    async def dispatch(self, request: Request, call_next) -> Response:
        # TODO: check request against Redis-backed token bucket keyed by
        # user_id (if authenticated) or client IP, per endpoint group limits
        # defined in Settings.RATE_LIMIT_*. Raise RateLimitedError (core/exceptions.py)
        # when exceeded, mapped automatically to a 429 by the registered handler.
        return await call_next(request)
