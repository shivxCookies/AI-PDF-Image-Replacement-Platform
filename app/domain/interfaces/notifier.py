"""
NotifierInterface -- abstraction over how a notification actually gets
delivered (in-app row today, email/push later). Implemented under
app/infrastructure/notifications/.
"""

from abc import ABC, abstractmethod


class NotifierInterface(ABC):
    @abstractmethod
    async def notify(self, user_id: str, notification_type: str, message: str, job_id: str | None = None) -> None:
        ...
