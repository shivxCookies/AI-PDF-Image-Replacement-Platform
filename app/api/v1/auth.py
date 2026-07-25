"""
Auth routes (Module: auth).

Presentation-layer only, per the Clean Architecture design: this file will
parse requests, call exactly one service method, and map the result to a
response schema. No business logic here -- endpoint implementations land in
the API implementation phase, once app/services/auth_service.py and
app/schemas/auth.py exist.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["auth"])

# TODO: implement endpoints per the API specification (Module: Auth).
# Example shape once implemented:
#
# @router.get("/")
# async def list_auth(service = Depends(get_auth_service)):
#     ...
