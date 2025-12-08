from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from app.config import settings


class Base(DeclarativeBase):
	pass


engine: AsyncEngine = create_async_engine(settings.database_url, echo=False)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


@asynccontextmanager
async def get_session() -> AsyncIterator[AsyncSession]:
	session = SessionLocal()
	try:
		yield session
		await session.commit()
	except Exception:  # pragma: no cover - defensive rollback
		await session.rollback()
		raise
	finally:
		await session.close()


async def init_db() -> None:
	from app import models  # noqa: F401 - ensure model discovery

	async with engine.begin() as conn:
		await conn.run_sync(Base.metadata.create_all)
