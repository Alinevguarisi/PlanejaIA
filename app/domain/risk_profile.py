"""
Regras de domínio: perfil de risco → alocação renda fixa vs renda variável e parâmetros para simulação.
"""

from typing import Literal

PerfilRisco = Literal["conservador", "moderado", "arrojado"]


# (percentual_renda_fixa, percentual_renda_variavel)
ALOCACAO: dict[PerfilRisco, tuple[float, float]] = {
    "conservador": (0.80, 0.20),
    "moderado": (0.50, 0.50),
    "arrojado": (0.20, 0.80),
}

# Retorno esperado anual (média) e desvio padrão por perfil - simplificado
# RF: ~0.10 (10% a.a.), RV: média maior e desvio maior
RETORNO_RF_MEDIA = 0.10
RETORNO_RF_DESVIO = 0.02
RETORNO_RV_MEDIA = 0.12
RETORNO_RV_DESVIO = 0.18


def get_alocacao_por_perfil(perfil: PerfilRisco) -> tuple[float, float]:
    """Retorna (pct_renda_fixa, pct_renda_variavel)."""
    return ALOCACAO.get(perfil, (0.5, 0.5))


def get_retorno_esperado_anual(perfil: PerfilRisco) -> tuple[float, float]:
    """Retorna (média_retorno_anual, desvio_padrao) para uso em Monte Carlo."""
    rf, rv = get_alocacao_por_perfil(perfil)
    media = rf * RETORNO_RF_MEDIA + rv * RETORNO_RV_MEDIA
    # Aproximação desvio combinado (simplificada)
    desvio = (rf * RETORNO_RF_DESVIO**2 + rv * RETORNO_RV_DESVIO**2) ** 0.5
    return media, desvio


def get_descricao_perfil(perfil: PerfilRisco) -> str:
    """Descrição curta do perfil para a explicação."""
    textos = {
        "conservador": "conservador (maior parte em renda fixa, menor volatilidade)",
        "moderado": "moderado (equilíbrio entre renda fixa e variável)",
        "arrojado": "arrojado (maior exposição à renda variável, maior risco e potencial de retorno)",
    }
    return textos.get(perfil, "moderado")
