"""
Previews routes (Module: previews).

Presentation-layer only, per the Clean Architecture design: this file will
parse requests, call exactly one service method, and map the result to a
response schema. No business logic here -- endpoint implementations land in
the API implementation phase, once app/services/previews_service.py and
app/schemas/previews.py exist.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/previews", tags=["previews"])

# TODO: implement endpoints per the API specification (Module: Previews).
# Example shape once implemented:
#
# @router.get("/")
# async def list_previews(service = Depends(get_previews_service)):
#     ...
