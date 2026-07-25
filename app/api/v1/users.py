"""
Users routes (Module: users).

Presentation-layer only, per the Clean Architecture design: this file will
parse requests, call exactly one service method, and map the result to a
response schema. No business logic here -- endpoint implementations land in
the API implementation phase, once app/services/users_service.py and
app/schemas/users.py exist.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])

# TODO: implement endpoints per the API specification (Module: Users).
# Example shape once implemented:
#
# @router.get("/")
# async def list_users(service = Depends(get_users_service)):
#     ...
