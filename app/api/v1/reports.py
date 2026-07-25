"""
Reports routes (Module: reports).

Presentation-layer only, per the Clean Architecture design: this file will
parse requests, call exactly one service method, and map the result to a
response schema. No business logic here -- endpoint implementations land in
the API implementation phase, once app/services/reports_service.py and
app/schemas/reports.py exist.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/reports", tags=["reports"])

# TODO: implement endpoints per the API specification (Module: Reports).
# Example shape once implemented:
#
# @router.get("/")
# async def list_reports(service = Depends(get_reports_service)):
#     ...
