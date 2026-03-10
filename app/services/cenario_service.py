"""
Serviço CRUD de cenários (salvar/recuperar).
"""

from app.models.schemas import CenarioCreate, CenarioResponse, SimulacaoCompletaInput
from app.repository import CenarioRepository


class CenarioService:
    def __init__(self, repository: CenarioRepository):
        self._repo = repository

    async def criar(self, body: CenarioCreate) -> CenarioResponse:
        p = body.payload
        c = await self._repo.create(
            nome=body.nome,
            salario_mensal=float(p.salario_mensal),
            gastos_fixos_mensais=float(p.gastos_fixos_mensais),
            valor_investir=float(p.valor_investir),
            perfil_risco=p.perfil_risco,
            payload_entrada=p.model_dump(mode="json"),
        )
        return CenarioResponse(
            id=str(c.id),
            nome=c.nome,
            payload=p.model_dump(mode="json"),
            created_at=c.created_at.isoformat() if c.created_at else "",
        )

    async def obter(self, id: str) -> CenarioResponse | None:
        c = await self._repo.get_by_id(id)
        if not c:
            return None
        return CenarioResponse(
            id=str(c.id),
            nome=c.nome,
            payload=dict(c.payload_entrada) if c.payload_entrada else {},
            created_at=c.created_at.isoformat() if c.created_at else "",
        )

    async def listar(self, limit: int = 20, offset: int = 0) -> dict:
        items, total = await self._repo.listar(limit=limit, offset=offset)
        return {
            "items": [
                {
                    "id": str(c.id),
                    "nome": c.nome,
                    "created_at": c.created_at.isoformat() if c.created_at else "",
                }
                for c in items
            ],
            "total": total,
        }
