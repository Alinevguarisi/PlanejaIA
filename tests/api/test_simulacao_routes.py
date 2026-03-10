import pytest
from decimal import Decimal


def test_post_simulacao_completa_minimo(client, payload_minimo):
    # Stateless: não depende de DB para simulação
    response = client.post(
        "/api/v1/simulacao/completa",
        json=payload_minimo.model_dump(mode="json"),
    )
    assert response.status_code == 200
    data = response.json()
    assert "estrategia_dividas" in data
    assert "amortizacao_detalhada" in data
    assert "projecao_patrimonial" in data
    assert "explicacao" in data
    assert "cenario_conservador" in data["projecao_patrimonial"]
    assert "ano_5" in data["projecao_patrimonial"]["cenario_conservador"]


def test_post_simulacao_completa_com_dividas(client, payload_com_dividas):
    response = client.post(
        "/api/v1/simulacao/completa",
        json=payload_com_dividas.model_dump(mode="json"),
    )
    assert response.status_code == 200
    data = response.json()
    assert data["estrategia_dividas"]["recomendada"] in ("snowball", "avalanche")
    assert "snowball" in data["estrategia_dividas"]
    assert "avalanche" in data["estrategia_dividas"]
    assert len(data["amortizacao_detalhada"]["meses"]) >= 0


def test_post_simulacao_payload_invalido(client):
    # Salário negativo ou tipo errado
    response = client.post(
        "/api/v1/simulacao/completa",
        json={
            "salario_mensal": -1000,
            "gastos_fixos_mensais": 500,
            "valor_investir": 100,
            "perfil_risco": "moderado",
            "dividas": [],
        },
    )
    assert response.status_code == 422


def test_post_simulacao_dividas(client, payload_com_dividas):
    response = client.post(
        "/api/v1/simulacao/dividas",
        json=payload_com_dividas.model_dump(mode="json"),
    )
    assert response.status_code == 200
    data = response.json()
    assert "recomendada" in data
    assert "snowball" in data and "avalanche" in data


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"estado": "ok"}
