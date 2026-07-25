"""
Async SQLAlchemy engine + session factory.

No ORM models are defined yet (models/ is intentionally empty pending the
next implementation phase) — this module only sets up the connection
machinery so `core/dependencies.py` has something real to provide via
`get_db_session()`.
"""

from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import get_settings

settings = get_settings()

engine = create_async_engine(
    settings.DATABASE_URL,
    pool_size=settings.DATABASE_POOL_SIZE,
    max_overflow=settings.DATABASE_MAX_OVERFLOW,
    echo=settings.DEBUG,
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Request-scoped session generator. Yields one session per request and
    guarantees it's closed afterward, regardless of success or exception.
    """
    async with AsyncSessionLocal() as session:
        yield session
