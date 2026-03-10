from pydantic import BaseModel, Field
from typing import Literal
from decimal import Decimal


PerfilRisco = Literal["conservador", "moderado", "arrojado"]


class DividaInput(BaseModel):
    """Uma dívida para simulação."""

    nome: str = Field(..., min_length=1, max_length=200, description="Nome ou identificação da dívida")
    valor_total: Decimal = Field(..., gt=0, description="Saldo devedor total (R$)")
    taxa_juros_anual: Decimal = Field(..., ge=0, lt=10, description="Taxa de juros anual (ex.: 0,1899 = 18,99%)")
    parcela_minima: Decimal = Field(..., ge=0, description="Parcela mínima mensal (R$)")
    prazo_meses: int = Field(..., ge=1, le=600, description="Prazo em meses")


class SimulacaoCompletaInput(BaseModel):
    """Entrada para simulação completa (dívidas + investimento)."""

    salario_mensal: Decimal = Field(..., gt=0, description="Salário líquido mensal (R$)")
    gastos_fixos_mensais: Decimal = Field(..., ge=0, description="Gastos fixos mensais (R$)")
    valor_investir: Decimal = Field(..., ge=0, description="Valor disponível para investir por mês (R$)")
    perfil_risco: PerfilRisco = Field(..., description="Perfil de risco: conservador, moderado ou arrojado")
    dividas: list[DividaInput] = Field(default_factory=list, max_length=50, description="Lista de dívidas")


class EstrategiaResult(BaseModel):
    total_juros: float
    meses_ate_quitar: int
    cronograma_resumo: list[dict]
    cronograma: list[dict] | None = None


class EstrategiaDividasOutput(BaseModel):
    recomendada: Literal["snowball", "avalanche"]
    snowball: EstrategiaResult
    avalanche: EstrategiaResult


class ProjecaoCenario(BaseModel):
    ano_5: float
    ano_10: float
    ano_20: float


class MonteCarloPercentis(BaseModel):
    ano_5: dict[str, float] | None = None
    ano_10: dict[str, float] | None = None
    ano_20: dict[str, float] | None = None


class ProjecaoPatrimonialOutput(BaseModel):
    cenario_conservador: ProjecaoCenario
    cenario_moderado: ProjecaoCenario
    cenario_arrojado: ProjecaoCenario
    monte_carlo_percentis: MonteCarloPercentis | None = None


class SimulacaoCompletaOutput(BaseModel):
    estrategia_dividas: EstrategiaDividasOutput
    amortizacao_detalhada: dict
    projecao_patrimonial: ProjecaoPatrimonialOutput
    explicacao: str


class SimulacaoDebtsOutput(BaseModel):
    recomendada: Literal["snowball", "avalanche"]
    snowball: EstrategiaResult
    avalanche: EstrategiaResult


# Cenários (CRUD)
class CenarioCreate(BaseModel):
    nome: str = Field(..., min_length=1, max_length=200)
    payload: SimulacaoCompletaInput


class CenarioResponse(BaseModel):
    id: str
    nome: str
    payload: dict
    created_at: str
