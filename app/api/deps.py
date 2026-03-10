"""
Injeção de dependências: services e sessão de banco.
"""

from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from app.config import get_settings
from app.services import SimulacaoService, CenarioService
from app.repository import CenarioRepository


# Engine e sessão async (lazy init no main)
_engine = None
_async_session_factory = None


def get_engine():
    global _engine, _async_session_factory
    if _engine is None:
        settings = get_settings()
        _engine = create_async_engine(
            settings.database_url.replace("postgresql://", "postgresql+asyncpg://") if "asyncpg" not in settings.database_url else settings.database_url,
            echo=settings.debug,
        )
        _async_session_factory = async_sessionmaker(_engine, class_=AsyncSession, expire_on_commit=False, autoflush=False)
    return _engine


def get_session_factory():
    get_engine()
    return _async_session_factory


async def get_db():
    """Yield async session; commit/rollback handled by caller or middleware."""
    factory = get_session_factory()
    async with factory() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


def get_simulacao_service() -> SimulacaoService:
    return SimulacaoService()


def get_cenario_service(db: Annotated[AsyncSession, Depends(get_db)]) -> CenarioService:
    repo = CenarioRepository(db)
    return CenarioService(repo)
