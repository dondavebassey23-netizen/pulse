
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """
    Shared base class for all SQLAlchemy database models.

    Future models, such as User and Monitor, will inherit from Base.
    Alembic uses Base.metadata to discover their database tables.
    """

    pass