from sqlalchemy import Column, String, Numeric, Integer, DateTime, Text, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func
import uuid

Base = declarative_base()


def gen_uuid():
    return str(uuid.uuid4())


class CenarioModel(Base):
    __tablename__ = "cenarios"

    id = Column(UUID(as_uuid=False), primary_key=True, default=gen_uuid)
    nome = Column(String(200), nullable=False)
    salario_mensal = Column(Numeric(15, 2), nullable=False)
    gastos_fixos_mensais = Column(Numeric(15, 2), nullable=False)
    valor_investir = Column(Numeric(15, 2), nullable=False)
    perfil_risco = Column(String(20), nullable=False)
    payload_entrada = Column(JSONB, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class SimulacaoModel(Base):
    __tablename__ = "simulacoes"

    id = Column(UUID(as_uuid=False), primary_key=True, default=gen_uuid)
    cenario_id = Column(UUID(as_uuid=False), ForeignKey("cenarios.id", ondelete="CASCADE"), nullable=False)
    estrategia_recomendada = Column(String(20), nullable=False)
    resumo = Column(JSONB)
    amortizacao_json = Column(JSONB)
    projecao_5_10_20 = Column(JSONB)
    explicacao_texto = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
