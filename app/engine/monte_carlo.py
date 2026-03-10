"""
Motor: simulação Monte Carlo simplificada para projeção de patrimônio com incerteza.
Gera N trajetórias com retorno anual aleatório (normal ou log-normal) e calcula percentis.
Implementação manual (sem libs financeiras).
"""

import random
from typing import Any


def _taxa_anual_para_mensal(taxa_anual: float) -> float:
    return (1.0 + taxa_anual) ** (1.0 / 12.0) - 1.0


def _projecao_um_ano(
    patrimonio: float,
    aporte_mensal: float,
    retorno_anual: float,
) -> float:
    """Aplica 12 meses de juros compostos com aportes; retorno_anual é o retorno desse ano."""
    i_m = _taxa_anual_para_mensal(retorno_anual)
    for _ in range(12):
        patrimonio = patrimonio * (1.0 + i_m) + aporte_mensal
    return patrimonio


def simulacao_monte_carlo(
    valor_inicial: float,
    aporte_mensal: float,
    anos: int,
    media_retorno_anual: float,
    desvio_retorno_anual: float,
    n_simulacoes: int = 1000,
    seed: int | None = None,
) -> dict[str, Any]:
    """
    Simula N trajetórias de patrimônio ao longo de `anos` anos.
    Retorno anual em cada ano é sorteado de N(media, desvio) (limitado para não quebrar).
    Retorna: {"patrimonios_finais": list, "percentis": {5: float, 50: float, 95: float}, "trajetorias_ano": {ano: [p5, p50, p95]}}
    """
    if seed is not None:
        random.seed(seed)
    patrimonios_finais = []
    # trajetorias_por_ano[ano] = lista de patrimônios naquele ano (após 12*ano meses)
    trajetorias_por_ano = [[] for _ in range(anos + 1)]
    for _ in range(n_simulacoes):
        pat = float(valor_inicial)
        trajetorias_por_ano[0].append(pat)
        for a in range(anos):
            ret = random.gauss(media_retorno_anual, desvio_retorno_anual)
            ret = max(-0.99, min(2.0, ret))
            pat = _projecao_um_ano(pat, aporte_mensal, ret)
            trajetorias_por_ano[a + 1].append(pat)
        patrimonios_finais.append(pat)
    # Percentis do valor final
    patrimonios_finais.sort()
    p5 = patrimonios_finais[int(0.05 * n_simulacoes)] if n_simulacoes >= 20 else patrimonios_finais[0]
    p50 = patrimonios_finais[int(0.50 * n_simulacoes)] if n_simulacoes >= 2 else patrimonios_finais[0]
    p95 = patrimonios_finais[int(0.95 * n_simulacoes)] if n_simulacoes >= 20 else patrimonios_finais[-1]
    trajetorias_ano = {}
    for a in range(anos + 1):
        arr = trajetorias_por_ano[a]
        arr.sort()
        trajetorias_ano[a] = {
            "p5": round(arr[int(0.05 * len(arr))], 2) if len(arr) >= 20 else round(arr[0], 2),
            "p50": round(arr[int(0.50 * len(arr))], 2) if len(arr) >= 2 else round(arr[0], 2),
            "p95": round(arr[int(0.95 * len(arr))], 2) if len(arr) >= 20 else round(arr[-1], 2),
        }
    return {
        "patrimonios_finais": patrimonios_finais,
        "percentis": {"p5": round(p5, 2), "p50": round(p50, 2), "p95": round(p95, 2)},
        "trajetorias_ano": trajetorias_ano,
    }


def monte_carlo_multi_prazos(
    valor_inicial: float,
    aporte_mensal: float,
    media_anual: float,
    desvio_anual: float,
    prazos_anos: list[int],
    n_simulacoes: int = 500,
    seed: int | None = 42,
) -> dict[int, dict[str, float]]:
    """Retorna para cada prazo em prazos_anos os percentis p5, p50, p95."""
    out = {}
    for anos in prazos_anos:
        r = simulacao_monte_carlo(
            valor_inicial, aporte_mensal, anos,
            media_anual, desvio_anual, n_simulacoes, seed,
        )
        out[anos] = r["percentis"]
    return out
