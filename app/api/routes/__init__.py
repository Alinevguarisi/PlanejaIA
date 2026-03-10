from fastapi import APIRouter
from app.api.routes import simulacao, cenarios

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(simulacao.router, prefix="/simulacao", tags=["Simulação"])
api_router.include_router(cenarios.router, prefix="/cenarios", tags=["Cenários"])
