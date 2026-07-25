"""
Shared constants referenced across layers.

Numeric/tunable values that operators may want to change per-environment
live in Settings (core/config.py) instead — this file is for fixed,
non-environment-specific vocabulary shared between schemas, services, and
models (e.g. enum-like string sets), so they're defined once.
"""

SUPPORTED_PDF_MIME_TYPES = ["application/pdf"]

SUPPORTED_IMAGE_MIME_TYPES = [
    "image/png",
    "image/jpeg",
    "image/webp",
    "image/tiff",
    "image/bmp",
    "image/svg+xml",
]

# Mirrors the `job_status` Postgres enum defined in the Database Design doc.
JOB_STATUSES = [
    "queued",
    "processing",
    "awaiting_review",
    "completed",
    "failed",
    "cancelled",
]

# Mirrors the `detection_status` Postgres enum defined in the Database Design doc.
DETECTION_STATUSES = [
    "auto_approved",
    "pending_review",
    "approved",
    "rejected",
]

DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100
