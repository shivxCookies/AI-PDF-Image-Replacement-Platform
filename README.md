# AI-Powered PDF Image Replacement Platform — Backend

Production-ready **project skeleton** generated from the approved Architecture,
SRS, Database Design, API Design, and Backend Architecture documents. This
skeleton configures the application; it does **not** implement business
logic, authentication, database models, or API endpoints — see
"What's Implemented vs. Stubbed" below.

## Prerequisites
- Python 3.11+
- PostgreSQL 15+
- Redis 7+
- Docker + Docker Compose (optional, for containerized setup)

## Local Setup (without Docker)

```bash
# 1. Create and activate a virtual environment
python3.11 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
cp .env.example .env
# edit .env with your local DATABASE_URL, REDIS_URL, JWT_SECRET, etc.

# 4. Start Postgres and Redis locally (via your own install, or docker run)

# 5. Run the API
uvicorn app.main:app --reload

# API docs available at http://localhost:8000/api/v1/docs
# Health check at http://localhost:8000/health
```

## Local Setup (with Docker)

```bash
cp .env.example .env
docker build -t pdf-replace-backend .
docker run --env-file .env -p 8000:8000 pdf-replace-backend
```

*(A full `docker-compose.yml` wiring up Postgres, Redis, the API, and a
Celery worker together is part of the deployment implementation phase, not
this skeleton.)*

## Running the Celery Worker

Once tasks are implemented (`app/workers/tasks/`):
```bash
celery -A app.workers.celery_app worker --loglevel=info --queues=default,heavy
```

## Database Migrations (Alembic)

Scaffolded and pointed at `app.db.base.Base`, but there is nothing to
migrate yet since `app/models/` are placeholders. Once models are
implemented and imported into `app/db/migrations/env.py`:
```bash
alembic revision --autogenerate -m "create initial tables"
alembic upgrade head
```

## Running Tests

```bash
pytest
```
Test directories (`tests/unit`, `tests/integration`, `tests/benchmark`) contain
a README each explaining what belongs there; they're empty of actual tests
until the corresponding application code exists.

## Project Structure

See the Backend Architecture design document for the full folder-by-folder
rationale. Summary:

| Folder | Layer | Status in this skeleton |
|---|---|---|
| `app/core/` | Infrastructure (cross-cutting) | **Configured** — settings, logging, exceptions, middleware, DI wiring |
| `app/api/v1/` | Presentation | Routers wired and mounted; **no endpoint logic** |
| `app/schemas/` | Presentation (DTOs) | `common.py` implemented (response envelopes); per-resource schemas are placeholders |
| `app/domain/` | Domain | Interfaces (`interfaces/`) defined; entities are placeholders |
| `app/services/` | Application | Placeholders — no business logic per instruction |
| `app/repositories/` | Infrastructure | Placeholders — depend on `app/models/`, not yet implemented |
| `app/infrastructure/` | Infrastructure | Placeholders (storage, notifications, task queue adapters) |
| `app/models/` | Infrastructure | Placeholders — **no database models** per instruction |
| `app/ai_engine/` | Domain-specific logic | Placeholders |
| `app/pdf_processing/` | Domain-specific logic | Placeholders |
| `app/auth/` | Infrastructure | Placeholders — **no authentication** per instruction |
| `app/reports/` | Domain-specific logic | Placeholders |
| `app/workers/` | Infrastructure | Celery app **configured**; task bodies are placeholders |
| `app/utils/` | Shared | Placeholders |
| `app/db/` | Infrastructure | Session/engine and Alembic scaffold **configured**; no models to migrate yet |

## What's Implemented vs. Stubbed

**Fully configured (functional today):**
- FastAPI app factory, lifespan (startup/shutdown) hooks
- Pydantic Settings (environment-driven config)
- Structured logging (JSON in prod, readable console in dev)
- Exception hierarchy + handlers → standard error envelope
- CORS, request-ID middleware, timing middleware
- Rate-limit middleware *shape* (Redis-backed logic deferred)
- Dependency injection composition root (`core/dependencies.py`)
- SQLAlchemy async engine/session factory + Alembic scaffold
- Celery app configuration (queues, routing)
- All 14 API module routers, mounted and browsable in Swagger — return nothing yet

**Deliberately left as placeholders (future implementation phases):**
- Authentication mechanics (`app/auth/`) and `AuthService`
- Database models (`app/models/`)
- Repository implementations (`app/repositories/`, `app/infrastructure/`)
- All service-layer business logic (`app/services/`)
- API endpoint bodies (`app/api/v1/*.py`)
- AI engine detectors/fusion (`app/ai_engine/`)
- PDF processing (`app/pdf_processing/`)
- Report generation (`app/reports/`)
- Background worker task bodies (`app/workers/tasks/`)

## Next Implementation Phase

1. Database models (`app/models/`) + Alembic initial migration
2. Repository implementations (`app/repositories/`)
3. Authentication (`app/auth/` + `AuthService` + `get_current_user`)
4. Upload + Job Management services and endpoints
5. AI Engine + PDF Processing modules
6. Remaining services/endpoints, background worker tasks, report generation
