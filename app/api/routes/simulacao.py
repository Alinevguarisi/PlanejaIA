from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException

from app.models.schemas import SimulacaoCompletaInput, SimulacaoCompletaOutput, SimulacaoDebtsOutput
from app.api.deps import get_simulacao_service
from app.services import SimulacaoService

router = APIRouter()


@router.post("/completa", response_model=SimulacaoCompletaOutput, summary="Simulação completa")
def post_simulacao_completa(
    payload: SimulacaoCompletaInput,
    service: Annotated[SimulacaoService, Depends(get_simulacao_service)],
):
    """Simulação completa: dívidas (Snowball vs Avalanche), amortização mês a mês, projeção em 5/10/20 anos e explicação da estratégia recomendada."""
    erros = service.validar(payload)
    if erros:
        raise HTTPException(status_code=422, detail=erros)
    return service.simular_completo(payload)


@router.post("/dividas", response_model=SimulacaoDebtsOutput, summary="Apenas estratégia de dívidas")
def post_simulacao_dividas(
    payload: SimulacaoCompletaInput,
    service: Annotated[SimulacaoService, Depends(get_simulacao_service)],
):
    """Retorna só a comparação Snowball vs Avalanche e o cronograma de amortização."""
    erros = service.validar(payload)
    if erros:
        raise HTTPException(status_code=422, detail=erros)
    return service.simular_apenas_dividas(payload)
