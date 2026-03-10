"""
Motor: juros compostos com aportes mensais.
Implementação manual (sem bibliotecas de simulação financeira).
Fórmula mensal: Patrimônio(t) = Patrimônio(t-1) * (1 + i_m) + Aporte
i_m = (1 + i_anual)^(1/12) - 1
"""


def taxa_anual_para_mensal(taxa_anual: float) -> float:
    """Converte taxa de juros anual para taxa mensal equivalente (juros compostos)."""
    if taxa_anual <= -1:
        return -1.0
    return (1.0 + taxa_anual) ** (1.0 / 12.0) - 1.0


def projecao_patrimonial_mensal(
    valor_inicial: float,
    aporte_mensal: float,
    taxa_anual: float,
    meses: int,
) -> list[dict]:
    """
    Retorna a projeção mês a mês do patrimônio com juros compostos e aportes.

    Convenção: o aporte é feito no início de cada mês e, em seguida,
    os juros incidem sobre o saldo após o aporte.

    Cada item: {"mes": int, "patrimonio": float, "aportes_acumulados": float, "rendimentos": float}
    """
    i_m = taxa_anual_para_mensal(taxa_anual)
    patrimonio = float(valor_inicial)
    aportes_acum = float(valor_inicial)
    serie = []
    for t in range(1, meses + 1):
        # Aporte no início do mês
        patrimonio += aporte_mensal
        aportes_acum += aporte_mensal
        # Juros sobre o saldo após o aporte
        rendimento = patrimonio * i_m
        patrimonio = patrimonio + rendimento
        serie.append(
            {
                "mes": t,
                "patrimonio": round(patrimonio, 2),
                "aportes_acumulados": round(aportes_acum, 2),
                "rendimentos": round(rendimento, 2),
            }
        )
    return serie


def patrimonio_final(
    valor_inicial: float,
    aporte_mensal: float,
    taxa_anual: float,
    meses: int,
) -> float:
    """Retorna apenas o valor do patrimônio ao final do período."""
    serie = projecao_patrimonial_mensal(valor_inicial, aporte_mensal, taxa_anual, meses)
    return serie[-1]["patrimonio"] if serie else float(valor_inicial)
