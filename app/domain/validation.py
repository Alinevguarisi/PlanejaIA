"""
Regras de domínio: validações adicionais (além do Pydantic).
Ex.: salário >= gastos fixos + parcelas mínimas; parcela mínima compatível com dívida.
"""

from decimal import Decimal
from typing import Any


def validar_cenario_entrada(
    salario_mensal: Decimal,
    gastos_fixos_mensais: Decimal,
    dividas: list[dict],
) -> list[str]:
    """
    Retorna lista de mensagens de erro (vazia se válido).
    - Salário deve cobrir gastos fixos.
    - Parcela mínima de cada dívida deve ser positiva quando valor_total > 0.
    """
    erros = []
    if salario_mensal < gastos_fixos_mensais:
        erros.append("Salário mensal não pode ser menor que os gastos fixos mensais.")
    total_minimo = sum(float(d.get("parcela_minima", 0)) for d in dividas)
    if salario_mensal < gastos_fixos_mensais + Decimal(str(total_minimo)):
        erros.append("Salário deve cobrir gastos fixos e o total das parcelas mínimas das dívidas.")
    for d in dividas:
        if float(d.get("valor_total", 0)) > 0 and float(d.get("parcela_minima", 0)) <= 0:
            erros.append(f"Parcela mínima inválida para a dívida '{d.get('nome', '')}'.")
    return erros
