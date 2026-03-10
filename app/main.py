from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from app.config import get_settings
from app.api.deps import get_engine, get_session_factory
from app.api.routes import api_router
from app.models.db_models import Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    import os
    engine = get_engine()
    # Criar tabelas se necessário (em produção use Alembic). Em teste ou sem DB, não bloqueia.
    if os.getenv("TESTING") != "1":
        try:
            async with engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
        except Exception:
            pass  # DB pode não estar disponível (ex.: testes só de simulação)
    yield
    await engine.dispose()


app = FastAPI(
    title="PlanejaIA",
    description="API de planejamento financeiro pessoal — Fase 1 MVP. Simula dívidas (Snowball vs Avalanche), projeção patrimonial e cenários de investimento.",
    version="0.1.0",
    lifespan=lifespan,
    openapi_tags=[
        {"name": "Simulação", "description": "Simulação completa e comparação de estratégias de dívidas."},
        {"name": "Cenários", "description": "Salvar e listar cenários de entrada."},
    ],
)
app.include_router(api_router)


@app.get("/health", summary="Saúde da API")
def health():
    """Verifica se o backend está no ar."""
    return {"estado": "ok"}
