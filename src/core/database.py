import os
import importlib
import pkgutil
from typing import Generator, AsyncIterator

from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlmodel import SQLModel, Session, create_engine

from src.settings import settings

# ---------------------------------------------------------------------------
# Database URL & Engine setup
# ---------------------------------------------------------------------------

DATABASE_URL: str = (
    f"postgresql://{settings.DB_USERNAME}:{settings.DB_PASSWORD}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"
)
engine = create_engine(
    DATABASE_URL, echo=os.getenv("DB_ECHO", "false").lower() == "true"
)

ASYNC_DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://", 1)
async_engine = create_async_engine(
    ASYNC_DATABASE_URL, echo=os.getenv("DB_ECHO", "false").lower() == "true"
)

SessionLocal = sessionmaker(bind=engine, class_=Session, expire_on_commit=False)
AsyncSessionLocal = async_sessionmaker(
    bind=async_engine, class_=AsyncSession, expire_on_commit=False
)


# ---------------------------------------------------------------------------
# Dependency helpers for FastAPI routers
# ---------------------------------------------------------------------------


def get_session() -> Generator[Session, None, None]:
    """Yield a standard (synchronous) SQLModel Session."""
    with SessionLocal() as session:
        yield session


async def get_async_session() -> AsyncIterator[AsyncSession]:
    """Yield an AsyncSession for async endpoints. Not used yet but provided for completeness."""
    async with AsyncSessionLocal() as session:  # type: ignore[attr-defined]
        yield session


# ---------------------------------------------------------------------------
# Database initialisation helper
# ---------------------------------------------------------------------------


def _import_orm_models() -> None:
    try:
        from common_py.repo import orm as orm_pkg  # type: ignore
    except ImportError:
        try:
            from common_py.common_py.repo import orm as orm_pkg  # type: ignore
        except ImportError:
            return

    for _, modname, _ in pkgutil.walk_packages(
        orm_pkg.__path__, orm_pkg.__name__ + "."
    ):
        importlib.import_module(modname)


def init_db() -> None:
    _import_orm_models()

    SQLModel.metadata.create_all(engine)
