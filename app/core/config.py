"""
Application configuration.

Single source of truth for all environment-driven settings, loaded once at
process startup via Pydantic Settings. Every other module reads config only
through an injected `Settings` instance (see core/dependencies.py) rather
than importing os.environ directly, so behavior stays testable and
environment-specific branching never leaks into business logic.
"""

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    # --- Application ---
    APP_NAME: str = "AI PDF Image Replacement Platform"
    API_V1_PREFIX: str = "/api/v1"
    ENVIRONMENT: Literal["development", "staging", "production"] = "development"
    DEBUG: bool = False

    # --- Database ---
    DATABASE_URL: str = Field(
        default="postgresql+asyncpg://postgres:postgres@localhost:5432/pdf_replace"
    )
    DATABASE_POOL_SIZE: int = 10
    DATABASE_MAX_OVERFLOW: int = 20

    # --- Redis / Celery ---
    REDIS_URL: str = "redis://localhost:6379/0"
    CELERY_BROKER_URL: str = "redis://localhost:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/2"

    # --- Auth ---
    JWT_SECRET: str = Field(default="CHANGE_ME_IN_PRODUCTION")
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_EXPIRY_MINUTES: int = 15
    JWT_REFRESH_EXPIRY_DAYS: int = 7
    GOOGLE_OAUTH_CLIENT_ID: str = ""

    # --- Storage ---
    STORAGE_BACKEND: Literal["local", "s3"] = "local"
    LOCAL_STORAGE_PATH: str = "./storage"
    S3_BUCKET: str = ""
    AWS_REGION: str = "us-east-1"
    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""

    # --- File / job limits ---
    MAX_PDF_PAGES: int = 1000
    MAX_UPLOAD_SIZE_MB: int = 200
    MAX_IMAGE_SIZE_MB: int = 20
    ALLOWED_IMAGE_FORMATS: list[str] = ["png", "jpg", "jpeg", "webp", "tiff", "bmp", "svg"]

    # --- AI Engine thresholds (tunable without a code change) ---
    AUTO_APPROVAL_THRESHOLD: float = 0.85
    MANUAL_REVIEW_THRESHOLD: float = 0.40

    # --- CORS ---
    CORS_ALLOWED_ORIGINS: list[str] = ["http://localhost:5173"]

    # --- Rate limiting ---
    RATE_LIMIT_DEFAULT: str = "60/minute"
    RATE_LIMIT_AUTH: str = "10/minute"
    RATE_LIMIT_UPLOAD: str = "20/minute"

    # --- Logging ---
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    LOG_JSON: bool = True  # structured JSON logs in staging/production


@lru_cache
def get_settings() -> Settings:
    """
    Cached settings accessor. Using lru_cache means the .env file / environment
    is only parsed once per process, and every call site gets the same instance
    unless explicitly overridden (e.g. in tests via dependency_overrides).
    """
    return Settings()
