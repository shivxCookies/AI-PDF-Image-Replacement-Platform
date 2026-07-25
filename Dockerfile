# --- Base image ---
FROM python:3.11-slim AS base

# System dependencies required by OpenCV / PyMuPDF / EasyOCR at runtime
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    tesseract-ocr \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# --- Dependencies layer (cached separately from app code for faster rebuilds) ---
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# --- Application code ---
COPY app ./app
COPY alembic.ini .

# Non-root user for defense-in-depth
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000

# Default command runs the API; the worker service overrides this command
# in docker-compose.yml to run `celery -A app.workers.celery_app worker`.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
