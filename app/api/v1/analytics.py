"""
Analytics routes (Module: analytics).

Presentation-layer only, per the Clean Architecture design: this file will
parse requests, call exactly one service method, and map the result to a
response schema. No business logic here -- endpoint implementations land in
the API implementation phase, once app/services/analytics_service.py and
app/schemas/analytics.py exist.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/analytics", tags=["analytics"])

# TODO: implement endpoints per the API specification (Module: Analytics).
# Example shape once implemented:
#
# @router.get("/")
# async def list_analytics(service = Depends(get_analytics_service)):
#     ...
