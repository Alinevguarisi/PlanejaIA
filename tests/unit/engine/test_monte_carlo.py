from app.engine.monte_carlo import simulacao_monte_carlo


def test_monte_carlo_reprodutivel_com_seed():
    r1 = simulacao_monte_carlo(0, 100, 5, 0.10, 0.15, n_simulacoes=100, seed=42)
    r2 = simulacao_monte_carlo(0, 100, 5, 0.10, 0.15, n_simulacoes=100, seed=42)
    assert r1["percentis"]["p50"] == r2["percentis"]["p50"]
    assert r1["percentis"]["p5"] == r2["percentis"]["p5"]
    assert r1["percentis"]["p95"] == r2["percentis"]["p95"]


def test_monte_carlo_p5_menor_p50_menor_p95():
    r = simulacao_monte_carlo(0, 100, 10, 0.10, 0.12, n_simulacoes=200, seed=1)
    assert r["percentis"]["p5"] <= r["percentis"]["p50"] <= r["percentis"]["p95"]


def test_monte_carlo_valores_positivos():
    r = simulacao_monte_carlo(1000, 50, 5, 0.08, 0.10, n_simulacoes=50, seed=0)
    assert r["percentis"]["p50"] > 0
    assert r["percentis"]["p5"] >= 0
