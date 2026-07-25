"""
Uploads routes (Module: uploads).

Presentation-layer only, per the Clean Architecture design: this file will
parse requests, call exactly one service method, and map the result to a
response schema. No business logic here -- endpoint implementations land in
the API implementation phase, once app/services/uploads_service.py and
app/schemas/uploads.py exist.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/uploads", tags=["uploads"])

# TODO: implement endpoints per the API specification (Module: Uploads).
# Example shape once implemented:
#
# @router.get("/")
# async def list_uploads(service = Depends(get_uploads_service)):
#     ...
