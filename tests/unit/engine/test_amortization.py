from app.engine.amortization import amortizacao_price_mensal, parcela_price


def test_amortizacao_soma_amortizacoes_igual_principal():
    pv = 10000.0
    taxa = 0.12
    n = 12
    cron, pmt = amortizacao_price_mensal(pv, taxa, n)
    assert len(cron) == n
    soma_amort = sum(l["amortizacao"] for l in cron)
    assert abs(soma_amort - pv) < 0.02
    assert cron[-1]["saldo_restante"] < 0.02


def test_amortizacao_ultima_parcela_zerando_saldo():
    cron, _ = amortizacao_price_mensal(5000, 0.18, 24)
    assert cron[-1]["saldo_restante"] < 0.02


def test_parcela_price_taxa_zero():
    # Taxa zero -> parcela = PV/n
    pmt = parcela_price(12000, 0, 12)
    assert abs(pmt - 1000) < 0.01
