"""
Script para criar tabelas no PostgreSQL (desenvolvimento).
Em produção use Alembic para migrations.
"""
import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from app.models.db_models import Base


async def main():
    import os
    url = os.getenv("DATABASE_URL", "postgresql+asyncpg://postgres:postgres@localhost:5432/planejaia")
    if not url.startswith("postgresql+asyncpg"):
        url = url.replace("postgresql://", "postgresql+asyncpg://", 1)
    engine = create_async_engine(url, echo=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await engine.dispose()
    print("Tabelas criadas.")


if __name__ == "__main__":
    asyncio.run(main())
