from __future__ import with_statement

import os
import importlib
import pkgutil
from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context
from sqlmodel import SQLModel

# Import the core database settings so we reuse the same DATABASE_URL
from src.core.database import DATABASE_URL

# -----------------------------------------------------------------------------
# Alembic configuration & logging
# -----------------------------------------------------------------------------

config = context.config

# If the ini file has no URL set (or you wish to override it with an env var), do so here.
if DATABASE_URL:
    config.set_main_option("sqlalchemy.url", DATABASE_URL)

# Interpret the config file for Python logging.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# -----------------------------------------------------------------------------
# Metadata: ensure we import *all* SQLModel entities before running migrations
# -----------------------------------------------------------------------------


def _import_orm_models() -> None:
    """Recursively import every module within src.repo.orm so that
    SQLModel.metadata is fully populated for Alembic's autogeneration.
    """
    try:
        from src.repo import orm as orm_pkg  # type: ignore
    except ImportError:
        try:
            # Handle codebase layout where the real package lives at src/src
            from src.src.repo import orm as orm_pkg  # type: ignore
        except ImportError:
            return

    for _, modname, _ in pkgutil.walk_packages(
        orm_pkg.__path__, orm_pkg.__name__ + "."
    ):
        importlib.import_module(modname)


_import_orm_models()

target_metadata = SQLModel.metadata

# -----------------------------------------------------------------------------
# Offline & online migration runners (adapted from Alembic template)
# -----------------------------------------------------------------------------


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""

    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
