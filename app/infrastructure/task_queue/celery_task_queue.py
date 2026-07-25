"""
CeleryTaskQueue -- TaskQueueInterface implementation wrapping Celery's
.delay()/.apply_async() calls, so services never import Celery directly.
"""

# TODO: implement class CeleryTaskQueue(TaskQueueInterface), referencing
# app/workers/celery_app.py for the configured Celery instance.
