"""
Aggregates every module router under a single /api/v1 prefix.

Individual endpoint logic is NOT implemented yet (see each module file's
docstring) -- this file only wires routers together so main.py has one
object to mount, and so the route tree is already navigable/testable via
FastAPI's auto-generated Swagger docs from day one of implementation.
"""

from fastapi import APIRouter

from app.api.v1 import (
    admin,
    analytics,
    auth,
    dashboard,
    detections,
    downloads,
    jobs,
    notifications,
    previews,
    reports,
    uploads,
    users,
)

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(uploads.router)
api_router.include_router(jobs.router)
api_router.include_router(detections.router)
api_router.include_router(previews.router)
api_router.include_router(reports.router)
api_router.include_router(downloads.router)
api_router.include_router(dashboard.router)
api_router.include_router(admin.router)
api_router.include_router(analytics.router)
api_router.include_router(notifications.router)
