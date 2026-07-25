"""
Notifications routes (Module: notifications).

Presentation-layer only, per the Clean Architecture design: this file will
parse requests, call exactly one service method, and map the result to a
response schema. No business logic here -- endpoint implementations land in
the API implementation phase, once app/services/notifications_service.py and
app/schemas/notifications.py exist.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/notifications", tags=["notifications"])

# TODO: implement endpoints per the API specification (Module: Notifications).
# Example shape once implemented:
#
# @router.get("/")
# async def list_notifications(service = Depends(get_notifications_service)):
#     ...
