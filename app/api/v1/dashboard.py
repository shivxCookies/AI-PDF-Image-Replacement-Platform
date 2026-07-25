"""
Dashboard routes (Module: dashboard).

Presentation-layer only, per the Clean Architecture design: this file will
parse requests, call exactly one service method, and map the result to a
response schema. No business logic here -- endpoint implementations land in
the API implementation phase, once app/services/dashboard_service.py and
app/schemas/dashboard.py exist.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

# TODO: implement endpoints per the API specification (Module: Dashboard).
# Example shape once implemented:
#
# @router.get("/")
# async def list_dashboard(service = Depends(get_dashboard_service)):
#     ...
