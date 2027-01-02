from collections.abc import Iterator
from functools import cache

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import load_settings


class Base(DeclarativeBase):
    pass


@cache
def get_engine() -> Engine:
    return create_engine(
        load_settings().database_url.get_secret_value(),
        pool_size=2,
        max_overflow=0,
        pool_timeout=10,
        pool_pre_ping=True,
        connect_args={"connect_timeout": 10},
        hide_parameters=True,
    )


SessionLocal = sessionmaker()


def get_session() -> Iterator[Session]:
    """The caller owns commits. Closing the session rolls back unfinished work."""
    with SessionLocal(bind=get_engine()) as session:
        yield session
