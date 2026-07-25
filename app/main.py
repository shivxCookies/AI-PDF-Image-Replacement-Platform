"""
FastAPI application entrypoint.

Wires together everything configured elsewhere in app/core/: settings,
logging, exception handlers, middleware, CORS, and the versioned API router.
No business logic lives here -- this file only assembles the application.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.exceptions import register_exception_handlers
from app.core.logging import configure_logging, get_logger
from app.core.middleware import RequestIdMiddleware, RateLimitMiddleware, TimingMiddleware

settings = get_settings()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Startup/shutdown hook.

    Startup: configure logging, log the active environment, and (in later
    phases) verify DB connectivity / warm any required clients.
    Shutdown: dispose of the DB engine's connection pool cleanly so the
    process doesn't leave dangling connections when it stops.
    """
    configure_logging(settings)
    logger.info(
        "Starting %s in %s mode (debug=%s)",
        settings.APP_NAME,
        settings.ENVIRONMENT,
        settings.DEBUG,
    )

    yield

    from app.db.session import engine

    await engine.dispose()
    logger.info("Shutdown complete.")


def create_app() -> FastAPI:
    """Application factory -- makes the app instantiable multiple times (tests, workers reusing config, etc.)."""

    app = FastAPI(
        title=settings.APP_NAME,
        version="1.0.0",
        openapi_url=f"{settings.API_V1_PREFIX}/openapi.json",
        docs_url=f"{settings.API_V1_PREFIX}/docs",
        redoc_url=f"{settings.API_V1_PREFIX}/redoc",
        lifespan=lifespan,
    )

    # --- CORS ---
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ALLOWED_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        expose_headers=["X-Request-Id", "X-RateLimit-Limit", "X-RateLimit-Remaining", "X-RateLimit-Reset"],
    )

    # --- Custom middleware ---
    # Order matters: Starlette applies middleware in reverse of add order,
    # so RequestIdMiddleware (added last) runs first per-request, ensuring
    # request_id exists before anything downstream (including rate limiting
    # and error handlers) might need to log or reference it.
    app.add_middleware(RateLimitMiddleware)
    app.add_middleware(TimingMiddleware)
    app.add_middleware(RequestIdMiddleware)

    # --- Exception handling ---
    register_exception_handlers(app)

    # --- Routes ---
    app.include_router(api_router, prefix=settings.API_V1_PREFIX)

    @app.get("/health", tags=["health"])
    async def health_check():
        """Liveness/readiness probe target for load balancers and orchestration."""
        return {"status": "ok", "environment": settings.ENVIRONMENT}

    return app


app = create_app()
