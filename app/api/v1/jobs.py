"""
Jobs routes (Module: jobs).

Presentation-layer only, per the Clean Architecture design: this file will
parse requests, call exactly one service method, and map the result to a
response schema. No business logic here -- endpoint implementations land in
the API implementation phase, once app/services/jobs_service.py and
app/schemas/jobs.py exist.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/jobs", tags=["jobs"])

# TODO: implement endpoints per the API specification (Module: Jobs).
# Example shape once implemented:
#
# @router.get("/")
# async def list_jobs(service = Depends(get_jobs_service)):
#     ...
