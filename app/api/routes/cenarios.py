from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException

from app.models.schemas import CenarioCreate, CenarioResponse
from app.api.deps import get_cenario_service
from app.services import CenarioService

router = APIRouter()


@router.post("", response_model=CenarioResponse, status_code=201, summary="Salvar cenário")
async def post_cenario(
    body: CenarioCreate,
    service: Annotated[CenarioService, Depends(get_cenario_service)],
):
    """Salva um cenário de entrada para reutilização."""
    return await service.criar(body)


@router.get("/{id}", response_model=CenarioResponse, summary="Obter cenário por ID")
async def get_cenario(
    id: str,
    service: Annotated[CenarioService, Depends(get_cenario_service)],
):
    """Retorna um cenário salvo por ID."""
    c = await service.obter(id)
    if not c:
        raise HTTPException(status_code=404, detail="Cenário não encontrado")
    return c


@router.get("", summary="Listar cenários")
async def listar_cenarios(
    service: Annotated[CenarioService, Depends(get_cenario_service)],
    limit: int = 20,
    offset: int = 0,
):
    """Lista cenários com paginação."""
    return await service.listar(limit=limit, offset=offset)
