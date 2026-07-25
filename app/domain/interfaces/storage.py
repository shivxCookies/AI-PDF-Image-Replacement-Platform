"""
StorageInterface -- abstraction over file storage so services never import
boto3 or the local filesystem directly. Implemented by
app/infrastructure/storage/{s3_storage,local_storage}.py.
"""

from abc import ABC, abstractmethod


class StorageInterface(ABC):
    @abstractmethod
    async def upload(self, key: str, content: bytes, content_type: str) -> str:
        """Stores content, returns the storage key/path."""
        ...

    @abstractmethod
    async def get_signed_url(self, key: str, expires_in_seconds: int = 900) -> str:
        """Returns a short-lived, time-limited URL for client-side download."""
        ...

    @abstractmethod
    async def delete(self, key: str) -> None:
        ...
