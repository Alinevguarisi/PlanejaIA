import os
import pytest
from decimal import Decimal
from fastapi.testclient import TestClient

# Evita conexão ao PostgreSQL no startup durante testes
os.environ["TESTING"] = "1"

from app.main import app
from app.models.schemas import SimulacaoCompletaInput, DividaInput


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def payload_minimo():
    """Payload válido mínimo (sem dívidas)."""
    return SimulacaoCompletaInput(
        salario_mensal=Decimal("8000.00"),
        gastos_fixos_mensais=Decimal("3500.00"),
        valor_investir=Decimal("500.00"),
        perfil_risco="moderado",
        dividas=[],
    )


@pytest.fixture
def payload_com_dividas():
    """Payload com duas dívidas para testar Snowball vs Avalanche."""
    return SimulacaoCompletaInput(
        salario_mensal=Decimal("10000.00"),
        gastos_fixos_mensais=Decimal("4000.00"),
        valor_investir=Decimal("500.00"),
        perfil_risco="moderado",
        dividas=[
            DividaInput(
                nome="Cartão",
                valor_total=Decimal("5000.00"),
                taxa_juros_anual=Decimal("0.18"),
                parcela_minima=Decimal("200.00"),
                prazo_meses=36,
            ),
            DividaInput(
                nome="Empréstimo",
                valor_total=Decimal("10000.00"),
                taxa_juros_anual=Decimal("0.03"),
                parcela_minima=Decimal("300.00"),
                prazo_meses=48,
            ),
        ],
    )
