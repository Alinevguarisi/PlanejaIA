"""
Motor: estratégias Snowball vs Avalanche para quitação de múltiplas dívidas.
- Avalanche: ordenar por taxa de juros (maior primeiro); excedente na mais cara.
- Snowball: ordenar por saldo (menor primeiro); excedente na menor.
Implementação manual mês a mês.
"""

from __future__ import annotations
from decimal import Decimal
from typing import Any


def _divida_dict(nome: str, valor_total: float, taxa_anual: float, parcela_minima: float, prazo_meses: int) -> dict[str, Any]:
    return {
        "nome": nome,
        "valor_total": valor_total,
        "saldo": valor_total,
        "taxa_anual": taxa_anual,
        "parcela_minima": parcela_minima,
        "prazo_meses": prazo_meses,
        "total_juros_pago": 0.0,
        "meses_ativos": 0,
    }


def _taxa_mensal(taxa_anual: float) -> float:
    return (1.0 + taxa_anual) ** (1.0 / 12.0) - 1.0


def _simular_mes_a_mes(
    dividas_in: list[dict],
    valor_disponivel_mensal: float,
    ordem_indices: list[int],
) -> tuple[list[dict], list[dict], float, int]:
    """
    Simula mês a mês até quitar todas. Ordem de prioridade do excedente = ordem_indices.
    dividas_in: lista de dict com nome, valor_total, taxa_anual, parcela_minima, prazo_meses.
    Retorna: (cronograma_geral, cronograma_resumo_por_divida, total_juros, meses_total).
    """
    dividas = [
        _divida_dict(
            d["nome"],
            float(d["valor_total"]),
            float(d["taxa_juros_anual"]),
            float(d["parcela_minima"]),
            int(d["prazo_meses"]),
        )
        for d in dividas_in
    ]
    n = len(dividas)
    cronograma_geral = []
    total_juros = 0.0
    mes = 0
    while True:
        mes += 1
        saldo_disponivel = valor_disponivel_mensal
        pagamentos_mes = [0.0] * n
        juros_mes = [0.0] * n
        # 1) Pagar parcela mínima em todas que ainda têm saldo
        for i in range(n):
            if dividas[i]["saldo"] <= 0:
                continue
            i_m = _taxa_mensal(dividas[i]["taxa_anual"])
            juros = dividas[i]["saldo"] * i_m
            parcela_min = dividas[i]["parcela_minima"]
            pago = min(parcela_min, saldo_disponivel, dividas[i]["saldo"] + juros)
            if pago <= 0:
                continue
            juros_pago = min(juros, pago)
            amort = pago - juros_pago
            pagamentos_mes[i] = pago
            juros_mes[i] = juros_pago
            saldo_disponivel -= pago
            dividas[i]["saldo"] = max(0.0, dividas[i]["saldo"] - amort)
            dividas[i]["total_juros_pago"] += juros_pago
            dividas[i]["meses_ativos"] = mes
            total_juros += juros_pago
        # 2) Excedente na dívida prioritária (primeira da ordem com saldo > 0)
        for idx in ordem_indices:
            if saldo_disponivel <= 0 or dividas[idx]["saldo"] <= 0:
                continue
            extra = min(saldo_disponivel, dividas[idx]["saldo"])
            if extra <= 0:
                continue
            pagamentos_mes[idx] += extra
            dividas[idx]["saldo"] -= extra
            saldo_disponivel -= extra
            if dividas[idx]["saldo"] < 1e-6:
                dividas[idx]["saldo"] = 0.0
        # Registro do mês
        linha = {"mes": mes, "dividas": []}
        for i in range(n):
            if pagamentos_mes[i] > 0 or dividas[i]["saldo"] > 0:
                linha["dividas"].append({
                    "nome": dividas[i]["nome"],
                    "pago": round(pagamentos_mes[i], 2),
                    "juros": round(juros_mes[i], 2),
                    "saldo_restante": round(dividas[i]["saldo"], 2),
                })
        cronograma_geral.append(linha)
        if all(d["saldo"] <= 0 for d in dividas):
            break
        if mes > 600:
            break
    # Resumo por dívida
    cronograma_resumo = [{"nome": d["nome"], "total_juros": d["total_juros_pago"], "meses_ativos": d["meses_ativos"]} for d in dividas]
    return cronograma_geral, cronograma_resumo, round(total_juros, 2), mes


def simular_avalanche(
    dividas: list[dict],
    valor_disponivel_mensal: float,
) -> tuple[list[dict], list[dict], float, int]:
    """Ordena por taxa_anual (maior primeiro). Retorna (cronograma_geral, resumo, total_juros, meses)."""
    indices = sorted(range(len(dividas)), key=lambda i: -float(dividas[i]["taxa_juros_anual"]))
    return _simular_mes_a_mes(dividas, valor_disponivel_mensal, indices)


def simular_snowball(
    dividas: list[dict],
    valor_disponivel_mensal: float,
) -> tuple[list[dict], list[dict], float, int]:
    """Ordena por valor_total (menor primeiro). Retorna (cronograma_geral, resumo, total_juros, meses)."""
    indices = sorted(range(len(dividas)), key=lambda i: float(dividas[i]["valor_total"]))
    return _simular_mes_a_mes(dividas, valor_disponivel_mensal, indices)


def comparar_estrategias(
    dividas: list[dict],
    valor_disponivel_mensal: float,
) -> dict[str, Any]:
    """
    Compara Snowball e Avalanche. Retorna dict com:
    recomendada, snowball: {total_juros, meses_ate_quitar, cronograma, cronograma_resumo},
    avalanche: idem.
    """
    if not dividas:
        # Cenário trivial: sem dívidas, nada a simular.
        return {
            "recomendada": "avalanche",
            "snowball": {
                "total_juros": 0.0,
                "meses_ate_quitar": 0,
                "cronograma": [],
                "cronograma_resumo": [],
            },
            "avalanche": {
                "total_juros": 0.0,
                "meses_ate_quitar": 0,
                "cronograma": [],
                "cronograma_resumo": [],
            },
        }

    cron_s, res_s, juros_s, meses_s = simular_snowball(dividas, valor_disponivel_mensal)
    cron_a, res_a, juros_a, meses_a = simular_avalanche(dividas, valor_disponivel_mensal)
    recomendada = "avalanche" if juros_a <= juros_s else "snowball"
    return {
        "recomendada": recomendada,
        "snowball": {
            "total_juros": juros_s,
            "meses_ate_quitar": meses_s,
            "cronograma": cron_s,
            "cronograma_resumo": res_s,
        },
        "avalanche": {
            "total_juros": juros_a,
            "meses_ate_quitar": meses_a,
            "cronograma": cron_a,
            "cronograma_resumo": res_a,
        },
    }
