"""
Downloads routes (Module: downloads).

Presentation-layer only, per the Clean Architecture design: this file will
parse requests, call exactly one service method, and map the result to a
response schema. No business logic here -- endpoint implementations land in
the API implementation phase, once app/services/downloads_service.py and
app/schemas/downloads.py exist.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/downloads", tags=["downloads"])

# TODO: implement endpoints per the API specification (Module: Downloads).
# Example shape once implemented:
#
# @router.get("/")
# async def list_downloads(service = Depends(get_downloads_service)):
#     ...
