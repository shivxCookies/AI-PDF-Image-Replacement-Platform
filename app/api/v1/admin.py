"""
Admin routes (Module: admin).

Presentation-layer only, per the Clean Architecture design: this file will
parse requests, call exactly one service method, and map the result to a
response schema. No business logic here -- endpoint implementations land in
the API implementation phase, once app/services/admin_service.py and
app/schemas/admin.py exist.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["admin"])

# TODO: implement endpoints per the API specification (Module: Admin).
# Example shape once implemented:
#
# @router.get("/")
# async def list_admin(service = Depends(get_admin_service)):
#     ...
