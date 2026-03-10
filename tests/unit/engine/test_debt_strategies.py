from app.engine.debt_strategies import simular_avalanche, simular_snowball, comparar_estrategias


def test_avalanche_menor_juros_que_snowball_quando_taxas_diferentes():
    # Dívida cara (18%) e barata (3%) -> Avalanche deve pagar menos juros
    dividas = [
        {"nome": "Cara", "valor_total": 5000, "taxa_juros_anual": 0.18, "parcela_minima": 150, "prazo_meses": 48},
        {"nome": "Barata", "valor_total": 5000, "taxa_juros_anual": 0.03, "parcela_minima": 120, "prazo_meses": 48},
    ]
    valor_mensal = 500
    _, _, juros_a, _ = simular_avalanche(dividas, valor_mensal)
    _, _, juros_s, _ = simular_snowball(dividas, valor_mensal)
    assert juros_a <= juros_s + 1  # Avalanche deve ser melhor ou igual (arredondamento)


def test_comparar_estrategias_retorna_recomendada():
    dividas = [
        {"nome": "A", "valor_total": 3000, "taxa_juros_anual": 0.15, "parcela_minima": 100, "prazo_meses": 36},
        {"nome": "B", "valor_total": 2000, "taxa_juros_anual": 0.05, "parcela_minima": 80, "prazo_meses": 36},
    ]
    r = comparar_estrategias(dividas, 400)
    assert r["recomendada"] in ("snowball", "avalanche")
    assert "snowball" in r and "avalanche" in r
    assert "total_juros" in r["snowball"] and "meses_ate_quitar" in r["snowball"]
    assert "cronograma" in r["avalanche"]


def test_sem_dividas_retorna_zero():
    r = comparar_estrategias([], 1000)
    assert r["snowball"]["total_juros"] == 0 and r["avalanche"]["total_juros"] == 0
    assert r["snowball"]["meses_ate_quitar"] == 0
