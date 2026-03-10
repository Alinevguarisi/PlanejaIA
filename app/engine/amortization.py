"""
Motor: amortização Price (parcela fixa).
Implementação manual.
PMT = PV * i_m * (1+i_m)^n / ((1+i_m)^n - 1)
Por mês: juros = saldo * i_m; amortização = PMT - juros; novo_saldo = saldo - amortização
"""


def taxa_anual_para_mensal(taxa_anual: float) -> float:
    if taxa_anual <= -1:
        return -1.0
    return (1.0 + taxa_anual) ** (1.0 / 12.0) - 1.0


def parcela_price(pv: float, taxa_anual: float, n_meses: int) -> float:
    """Calcula a parcela fixa no sistema Price."""
    if n_meses <= 0:
        return 0.0
    pv = float(pv)
    i_m = taxa_anual_para_mensal(taxa_anual)
    if abs(i_m) < 1e-12:
        return pv / n_meses
    fator = (1.0 + i_m) ** n_meses
    return pv * i_m * fator / (fator - 1.0)


def amortizacao_price_mensal(
    valor_principal: float,
    taxa_anual: float,
    n_meses: int,
) -> tuple[list[dict], float]:
    """
    Retorna (cronograma_mensal, parcela_fixa).
    Cronograma: lista de {"mes", "parcela", "juros", "amortizacao", "saldo_restante"}
    """
    pv = float(valor_principal)
    i_m = taxa_anual_para_mensal(taxa_anual)
    pmt = parcela_price(pv, taxa_anual, n_meses)
    cronograma = []
    saldo = pv
    for m in range(1, n_meses + 1):
        juros = saldo * i_m
        amort = pmt - juros
        if amort > saldo:
            amort = saldo
        saldo = saldo - amort
        if saldo < 1e-6:
            saldo = 0.0
        cronograma.append({
            "mes": m,
            "parcela": round(pmt, 2),
            "juros": round(juros, 2),
            "amortizacao": round(amort, 2),
            "saldo_restante": round(saldo, 2),
        })
    return cronograma, round(pmt, 2)
