"""
Declarative base for SQLAlchemy ORM models.

A shared naming convention for constraints (indexes, foreign keys, checks) is
set here so Alembic autogenerate produces consistent, predictable migration
names instead of SQLAlchemy's default auto-generated ones. Actual table
models are added under app/models/ in the database-implementation phase.
"""

from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase

NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=NAMING_CONVENTION)
