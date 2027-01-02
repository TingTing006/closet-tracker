from alembic import context
from alembic.util import CommandError
from sqlalchemy.exc import SQLAlchemyError

from app.database import Base, get_engine

# Import future model modules here so their tables join Base.metadata.
target_metadata = Base.metadata


def include_name(name, type_, parent_names):
    if type_ == "table":
        return name in target_metadata.tables
    return True


def run_online() -> None:
    try:
        connection = get_engine().connect()
    except (RuntimeError, SQLAlchemyError):
        raise CommandError("Cannot connect. Check DATABASE_URL, network and TLS.") from None

    with connection:
        if connection.dialect.default_schema_name != "public":
            raise CommandError("Expected public as the default schema.")
        if any(table.schema is not None for table in target_metadata.tables.values()):
            raise CommandError("Use the default schema for application tables.")
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            include_schemas=False,
            include_name=include_name,
            version_table_schema="public",
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    context.configure(
        dialect_name="postgresql", literal_binds=True, version_table_schema="public"
    )
    with context.begin_transaction():
        context.run_migrations()
else:
    run_online()
