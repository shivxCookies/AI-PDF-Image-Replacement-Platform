"""
Structured logging configuration.

Configures the root logger once at application startup. In production this
emits JSON lines (LOG_JSON=true) so logs are directly ingestible by
CloudWatch/ELK; in development it emits human-readable console output.
No business logic here — just formatting and handler setup.
"""

import logging
import sys
from datetime import datetime, timezone
from typing import Any

from app.core.config import Settings


class JsonFormatter(logging.Formatter):
    """Renders each log record as a single JSON line."""

    def format(self, record: logging.LogRecord) -> str:
        import json

        payload: dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        # request_id is attached by the RequestIdMiddleware via a logging filter
        if hasattr(record, "request_id"):
            payload["request_id"] = record.request_id
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        return json.dumps(payload)


def configure_logging(settings: Settings) -> None:
    """Call once from the FastAPI startup event (see main.py)."""
    root = logging.getLogger()
    root.setLevel(settings.LOG_LEVEL)

    # Clear any default handlers (e.g. from uvicorn's own setup) to avoid duplicate lines
    root.handlers.clear()

    handler = logging.StreamHandler(sys.stdout)
    if settings.LOG_JSON:
        handler.setFormatter(JsonFormatter())
    else:
        handler.setFormatter(
            logging.Formatter(
                "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
            )
        )
    root.addHandler(handler)

    # Quiet noisy third-party loggers unless we're debugging
    for noisy in ("botocore", "urllib3", "sqlalchemy.engine"):
        logging.getLogger(noisy).setLevel(
            logging.DEBUG if settings.DEBUG else logging.WARNING
        )


def get_logger(name: str) -> logging.Logger:
    """Standard accessor so call sites don't repeat logging.getLogger(__name__) config."""
    return logging.getLogger(name)
