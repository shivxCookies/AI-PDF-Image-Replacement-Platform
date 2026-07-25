# Integration tests

Test repositories against a real Postgres instance (e.g. via testcontainers)
and API endpoints end-to-end via FastAPI's TestClient with
`app.dependency_overrides` swapping in a test database session.

Populated once app/models/*.py and app/repositories/*.py are implemented.
