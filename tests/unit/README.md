# Unit tests

Test services and domain logic in isolation using fake repository/storage
implementations (no real DB, no network, no Celery). Because services depend
only on domain interfaces (see app/domain/interfaces/), a fake implementation
of `JobRepositoryInterface` can be constructed directly here without any
FastAPI or SQLAlchemy machinery -- this is the entire point of the
Dependency Inversion design in the backend architecture.

Populated once app/services/*.py are implemented.
