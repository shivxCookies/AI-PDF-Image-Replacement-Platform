"""
Notification service -- application layer, placeholder.

Will depend only on domain interfaces (constructor-injected), never on
SQLAlchemy/FastAPI directly, per the Clean Architecture design. Business
logic is implemented in a later phase once the corresponding repository
interfaces have concrete implementations.
"""

# TODO: implement NotificationService class per backend architecture design,
# Section "services/". Constructor should accept repository/storage/
# task_queue interfaces as parameters (dependency injection), not construct
# them internally.
