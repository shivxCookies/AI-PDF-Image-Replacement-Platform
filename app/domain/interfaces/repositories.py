"""
Repository interfaces (the "ports" the application/service layer depends on).

These are abstract contracts only -- no SQLAlchemy, no I/O. Concrete
implementations (SQLAlchemyUserRepository, etc.) are added under
app/repositories/ once app/models/ (ORM models) exist in the database
implementation phase. Defining the interfaces now lets services be written
against a stable contract regardless of implementation order.
"""

from abc import ABC, abstractmethod
from typing import Any


class RepositoryInterface(ABC):
    """Common shape every repository follows."""

    @abstractmethod
    async def get_by_id(self, id: str) -> Any | None:
        ...

    @abstractmethod
    async def create(self, entity: Any) -> Any:
        ...

    @abstractmethod
    async def update(self, entity: Any) -> Any:
        ...

    @abstractmethod
    async def delete(self, id: str) -> None:
        ...


class UserRepositoryInterface(RepositoryInterface):
    @abstractmethod
    async def get_by_email(self, email: str) -> Any | None:
        ...


class JobRepositoryInterface(RepositoryInterface):
    @abstractmethod
    async def list_for_user(self, user_id: str, status: str | None, limit: int, cursor: str | None) -> list[Any]:
        ...


class DetectionRepositoryInterface(RepositoryInterface):
    @abstractmethod
    async def list_for_job(self, job_id: str, status: str | None) -> list[Any]:
        ...


class ReplacementTaskRepositoryInterface(RepositoryInterface):
    pass


class ReportRepositoryInterface(RepositoryInterface):
    @abstractmethod
    async def get_by_job_id(self, job_id: str) -> Any | None:
        ...


class NotificationRepositoryInterface(RepositoryInterface):
    @abstractmethod
    async def list_for_user(self, user_id: str, unread_only: bool) -> list[Any]:
        ...
