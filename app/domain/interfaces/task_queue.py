"""
TaskQueueInterface -- abstraction over the background task queue so services
call `enqueue(...)` without importing Celery directly. Implemented by
app/infrastructure/task_queue/celery_task_queue.py.
"""

from abc import ABC, abstractmethod
from typing import Any


class TaskQueueInterface(ABC):
    @abstractmethod
    async def enqueue(self, task_name: str, **kwargs: Any) -> str:
        """Enqueues a background task, returns a task ID for tracking."""
        ...
