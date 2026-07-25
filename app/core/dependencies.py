"""
Composition root: FastAPI Depends() providers.

This is where domain interfaces get bound to concrete implementations,
per the Dependency Inversion design in the backend architecture doc.
Route handlers depend on these functions, never on concrete classes directly.

Service/repository providers are stubbed with NotImplementedError for now —
this phase only wires the *shape* of dependency injection; the actual
service and repository classes are implemented in later phases. Wiring it
now means route files written later only need to import from here.
"""

from collections.abc import AsyncGenerator

from fastapi import Depends, Header
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings, get_settings
from app.core.exceptions import UnauthenticatedError, ForbiddenError
from app.db.session import get_session


# --- Infrastructure-level providers ---

async def get_db(session: AsyncSession = Depends(get_session)) -> AsyncGenerator[AsyncSession, None]:
    """Thin re-export so route/service files depend on `get_db`, not on db.session directly."""
    yield session


def get_app_settings() -> Settings:
    return get_settings()


def get_storage(settings: Settings = Depends(get_app_settings)):
    """
    Returns the StorageInterface implementation matching the configured
    backend (local disk in development, S3 in production). Concrete
    implementations live under app/infrastructure/storage/ and are wired in
    once that module is implemented.
    """
    raise NotImplementedError(
        "Storage adapter wiring pending infrastructure/storage implementation phase."
    )


# --- Auth-related providers (mechanics implemented in a later phase) ---

async def get_current_user(
    authorization: str | None = Header(default=None),
    db: AsyncSession = Depends(get_db),
):
    """
    Decodes the bearer token, loads the corresponding user.
    Raises UnauthenticatedError for a missing/invalid/expired token.
    Left unimplemented deliberately — auth mechanics land in the
    authentication implementation phase (app/auth/, app/services/auth_service.py).
    """
    if authorization is None:
        raise UnauthenticatedError("Missing Authorization header.")
    raise NotImplementedError("Token verification pending auth implementation phase.")


async def require_admin(current_user=Depends(get_current_user)):
    """Role guard for admin-only endpoints. Composes on top of get_current_user."""
    if getattr(current_user, "role", None) != "admin":
        raise ForbiddenError("Admin role required.")
    return current_user


# --- Service providers (repositories/services implemented in later phases) ---
# Each of these will construct a concrete repository (SQLAlchemy-backed) and
# inject it into the corresponding service class, per the DI design.
# Left as explicit stubs — rather than omitted — so api/v1/*.py route files
# can be scaffolded now against a stable import path.

def get_job_service(db: AsyncSession = Depends(get_db)):
    raise NotImplementedError("JobService wiring pending services implementation phase.")


def get_auth_service(db: AsyncSession = Depends(get_db)):
    raise NotImplementedError("AuthService wiring pending services implementation phase.")


def get_user_service(db: AsyncSession = Depends(get_db)):
    raise NotImplementedError("UserService wiring pending services implementation phase.")


def get_detection_service(db: AsyncSession = Depends(get_db)):
    raise NotImplementedError("DetectionService wiring pending services implementation phase.")


def get_upload_service(db: AsyncSession = Depends(get_db)):
    raise NotImplementedError("UploadService wiring pending services implementation phase.")


def get_report_service(db: AsyncSession = Depends(get_db)):
    raise NotImplementedError("ReportService wiring pending services implementation phase.")


def get_dashboard_service(db: AsyncSession = Depends(get_db)):
    raise NotImplementedError("DashboardService wiring pending services implementation phase.")


def get_admin_service(db: AsyncSession = Depends(get_db)):
    raise NotImplementedError("AdminService wiring pending services implementation phase.")


def get_analytics_service(db: AsyncSession = Depends(get_db)):
    raise NotImplementedError("AnalyticsService wiring pending services implementation phase.")


def get_notification_service(db: AsyncSession = Depends(get_db)):
    raise NotImplementedError("NotificationService wiring pending services implementation phase.")
