"""
Detections routes (Module: detections).

Presentation-layer only, per the Clean Architecture design: this file will
parse requests, call exactly one service method, and map the result to a
response schema. No business logic here -- endpoint implementations land in
the API implementation phase, once app/services/detections_service.py and
app/schemas/detections.py exist.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/detections", tags=["detections"])

# TODO: implement endpoints per the API specification (Module: Detections).
# Example shape once implemented:
#
# @router.get("/")
# async def list_detections(service = Depends(get_detections_service)):
#     ...
