from app.engine.compound_interest import (
    taxa_anual_para_mensal,
    projecao_patrimonial_mensal,
    patrimonio_final,
)


def test_taxa_anual_para_mensal():
    # 12% a.a. -> mensal ~ 0.9489%
    i_m = taxa_anual_para_mensal(0.12)
    assert 0.009 < i_m < 0.010
    assert abs((1 + i_m) ** 12 - 1.12) < 1e-6


def test_projecao_zero_meses():
    serie = projecao_patrimonial_mensal(1000, 0, 0.12, 0)
    assert serie == []


def test_projecao_taxa_zero():
    # 12 meses, 100/mês, taxa 0 -> 1000 + 12*100 = 2200
    serie = projecao_patrimonial_mensal(1000, 100, 0, 12)
    assert len(serie) == 12
    assert serie[-1]["patrimonio"] == 2200.0


def test_projecao_patrimonial_mensal_12_meses():
    # Valor inicial 0, aporte 100, 12% a.a., 12 meses
    serie = projecao_patrimonial_mensal(0, 100, 0.12, 12)
    assert len(serie) == 12
    assert serie[0]["mes"] == 1
    assert serie[0]["patrimonio"] > 100
    assert serie[-1]["patrimonio"] > 12 * 100  # juros compostos
    # Aproximação: série de 12 termos com PMT=100 e i_m ~ 0.00949
    final = patrimonio_final(0, 100, 0.12, 12)
    assert 1200 < final < 1300
