"""
Abstração de persistência para cenários (PostgreSQL).
No MVP pode ser opcional; uso de SQLAlchemy async.
"""

from typing import Any
from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.db_models import CenarioModel


class CenarioRepository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def create(
        self,
        nome: str,
        salario_mensal: float,
        gastos_fixos_mensais: float,
        valor_investir: float,
        perfil_risco: str,
        payload_entrada: dict[str, Any],
    ) -> CenarioModel:
        c = CenarioModel(
            nome=nome,
            salario_mensal=salario_mensal,
            gastos_fixos_mensais=gastos_fixos_mensais,
            valor_investir=valor_investir,
            perfil_risco=perfil_risco,
            payload_entrada=payload_entrada,
        )
        self._session.add(c)
        await self._session.flush()
        await self._session.refresh(c)
        return c

    async def get_by_id(self, id: str | UUID) -> CenarioModel | None:
        result = await self._session.execute(select(CenarioModel).where(CenarioModel.id == str(id)))
        return result.scalars().first()

    async def listar(self, limit: int = 20, offset: int = 0) -> tuple[list[CenarioModel], int]:
        from sqlalchemy import func
        count_result = await self._session.execute(select(func.count()).select_from(CenarioModel))
        total = count_result.scalar() or 0
        q = select(CenarioModel).order_by(CenarioModel.created_at.desc()).limit(limit).offset(offset)
        result = await self._session.execute(q)
        items = list(result.scalars().all())
        return items, total
