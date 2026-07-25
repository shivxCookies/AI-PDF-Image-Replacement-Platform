"""
Celery application instance.

Configured (broker/backend URLs from Settings) but no tasks are implemented
yet -- task bodies land in the background worker implementation phase, once
the AI engine and PDF processing modules exist for them to call.
"""

from celery import Celery

from app.core.config import get_settings

settings = get_settings()

celery_app = Celery(
    "pdf_replace_worker",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
    include=[
        "app.workers.tasks.process_job_task",
        "app.workers.tasks.process_page_range_task",
        "app.workers.tasks.finalize_job_task",
        "app.workers.tasks.cleanup_task",
    ],
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    # Separate queues so a single large job can't starve small/fast jobs --
    # matches the "fast" vs "heavy" queue split from the architecture design.
    task_routes={
        "app.workers.tasks.process_page_range_task.*": {"queue": "heavy"},
        "app.workers.tasks.process_job_task.*": {"queue": "default"},
        "app.workers.tasks.finalize_job_task.*": {"queue": "default"},
        "app.workers.tasks.cleanup_task.*": {"queue": "default"},
    },
)
