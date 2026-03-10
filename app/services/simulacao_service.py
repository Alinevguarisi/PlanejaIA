"""
Orquestra motor financeiro e domain para montar a resposta da simulação completa.
"""

from decimal import Decimal
from app.engine import (
    comparar_estrategias,
    projecao_patrimonial_mensal,
    simulacao_monte_carlo,
)
from app.domain import get_retorno_esperado_anual, get_descricao_perfil, validar_cenario_entrada
from app.models.schemas import SimulacaoCompletaInput, SimulacaoCompletaOutput
from app.models.schemas import (
    EstrategiaDividasOutput,
    EstrategiaResult,
    ProjecaoCenario,
    ProjecaoPatrimonialOutput,
    MonteCarloPercentis,
)


class SimulacaoService:
    """Serviço de simulação completa (dívidas + projeção patrimonial + explicação)."""

    MESES_5 = 60
    MESES_10 = 120
    MESES_20 = 240
    MONTE_CARLO_SIMULACOES = 500
    MONTE_CARLO_SEED = 42

    def validar(self, payload: SimulacaoCompletaInput) -> list[str]:
        """Validação de domínio (além do Pydantic)."""
        dividas_dict = [d.model_dump() for d in payload.dividas]
        return validar_cenario_entrada(
            payload.salario_mensal,
            payload.gastos_fixos_mensais,
            dividas_dict,
        )

    def simular_completo(self, payload: SimulacaoCompletaInput) -> SimulacaoCompletaOutput:
        """Executa simulação completa e retorna DTO de resposta."""
        dividas_dict = [
            {
                "nome": d.nome,
                "valor_total": float(d.valor_total),
                "taxa_juros_anual": float(d.taxa_juros_anual),
                "parcela_minima": float(d.parcela_minima),
                "prazo_meses": d.prazo_meses,
            }
            for d in payload.dividas
        ]
        valor_investir = float(payload.valor_investir)
        perfil = payload.perfil_risco

        # 1) Estratégia de dívidas
        valor_para_dividas = float(payload.salario_mensal - payload.gastos_fixos_mensais)
        if dividas_dict:
            comp = comparar_estrategias(dividas_dict, valor_para_dividas)
            estrategia = EstrategiaDividasOutput(
                recomendada=comp["recomendada"],
                snowball=EstrategiaResult(
                    total_juros=comp["snowball"]["total_juros"],
                    meses_ate_quitar=comp["snowball"]["meses_ate_quitar"],
                    cronograma_resumo=comp["snowball"]["cronograma_resumo"],
                    cronograma=comp["snowball"]["cronograma"],
                ),
                avalanche=EstrategiaResult(
                    total_juros=comp["avalanche"]["total_juros"],
                    meses_ate_quitar=comp["avalanche"]["meses_ate_quitar"],
                    cronograma_resumo=comp["avalanche"]["cronograma_resumo"],
                    cronograma=comp["avalanche"]["cronograma"],
                ),
            )
            amort_detalhada = {
                "meses": comp[comp["recomendada"]]["cronograma"],
                "estrategia_utilizada": comp["recomendada"],
            }
        else:
            estrategia = EstrategiaDividasOutput(
                recomendada="avalanche",
                snowball=EstrategiaResult(total_juros=0, meses_ate_quitar=0, cronograma_resumo=[], cronograma=[]),
                avalanche=EstrategiaResult(total_juros=0, meses_ate_quitar=0, cronograma_resumo=[], cronograma=[]),
            )
            amort_detalhada = {"meses": [], "estrategia_utilizada": "avalanche"}

        # 2) Retornos por perfil (simplificado: RF 10%, RV 12% média; desvios fixos)
        media_c, desvio_c = get_retorno_esperado_anual("conservador")
        media_m, desvio_m = get_retorno_esperado_anual("moderado")
        media_a, desvio_a = get_retorno_esperado_anual("arrojado")

        def proj_anos(media: float, desvio: float, meses_5: int, meses_10: int, meses_20: int) -> ProjecaoCenario:
            s5 = projecao_patrimonial_mensal(0, valor_investir, media, meses_5)
            s10 = projecao_patrimonial_mensal(0, valor_investir, media, meses_10)
            s20 = projecao_patrimonial_mensal(0, valor_investir, media, meses_20)
            return ProjecaoCenario(
                ano_5=s5[-1]["patrimonio"] if s5 else 0,
                ano_10=s10[-1]["patrimonio"] if s10 else 0,
                ano_20=s20[-1]["patrimonio"] if s20 else 0,
            )

        projecao = ProjecaoPatrimonialOutput(
            cenario_conservador=proj_anos(media_c, desvio_c, self.MESES_5, self.MESES_10, self.MESES_20),
            cenario_moderado=proj_anos(media_m, desvio_m, self.MESES_5, self.MESES_10, self.MESES_20),
            cenario_arrojado=proj_anos(media_a, desvio_a, self.MESES_5, self.MESES_10, self.MESES_20),
            monte_carlo_percentis=None,
        )

        # Monte Carlo para o perfil escolhido
        media_p, desvio_p = get_retorno_esperado_anual(perfil)
        mc_5 = simulacao_monte_carlo(0, valor_investir, 5, media_p, desvio_p, self.MONTE_CARLO_SIMULACOES, self.MONTE_CARLO_SEED)
        mc_10 = simulacao_monte_carlo(0, valor_investir, 10, media_p, desvio_p, self.MONTE_CARLO_SIMULACOES, self.MONTE_CARLO_SEED)
        mc_20 = simulacao_monte_carlo(0, valor_investir, 20, media_p, desvio_p, self.MONTE_CARLO_SIMULACOES, self.MONTE_CARLO_SEED)
        projecao.monte_carlo_percentis = MonteCarloPercentis(
            ano_5=mc_5["percentis"],
            ano_10=mc_10["percentis"],
            ano_20=mc_20["percentis"],
        )

        # 3) Explicação
        explicacao = self._gerar_explicacao(
            payload,
            estrategia.recomendada,
            estrategia.snowball.total_juros,
            estrategia.avalanche.total_juros,
        )

        return SimulacaoCompletaOutput(
            estrategia_dividas=estrategia,
            amortizacao_detalhada=amort_detalhada,
            projecao_patrimonial=projecao,
            explicacao=explicacao,
        )

    def _gerar_explicacao(
        self,
        payload: SimulacaoCompletaInput,
        recomendada: str,
        juros_snowball: float,
        juros_avalanche: float,
    ) -> str:
        perfil_txt = get_descricao_perfil(payload.perfil_risco)
        partes = [
            f"Com base nos dados informados (salário R$ {payload.salario_mensal:.2f}, "
            f"gastos fixos R$ {payload.gastos_fixos_mensais:.2f}, "
            f"valor para investir R$ {payload.valor_investir:.2f}), "
            f"seu perfil foi considerado {perfil_txt}."
        ]
        if payload.dividas:
            if recomendada == "avalanche":
                partes.append(
                    f"Recomendamos a estratégia Avalanche para quitação das dívidas: "
                    f"ela minimiza o total de juros (R$ {juros_avalanche:.2f} vs R$ {juros_snowball:.2f} no Snowball), "
                    f"priorizando as dívidas com maior taxa de juros."
                )
            else:
                partes.append(
                    f"Recomendamos a estratégia Snowball para quitação das dívidas: "
                    f"você quita primeiro as dívidas menores, ganhando motivação com vitórias rápidas. "
                    f"O total de juros seria R$ {juros_snowball:.2f} (Avalanche: R$ {juros_avalanche:.2f})."
                )
        else:
            partes.append("Não há dívidas informadas; o valor para investir foi projetado nos cenários abaixo.")
        partes.append(
            "A projeção patrimonial considera aportes mensais fixos com juros compostos; "
            "os cenários conservador, moderado e arrojado refletem diferentes alocações entre renda fixa e variável. "
            "O Monte Carlo ilustra a faixa de resultados possíveis considerando a volatilidade."
        )
        return " ".join(partes)

    def simular_apenas_dividas(self, payload: SimulacaoCompletaInput):
        """Retorna apenas comparação Snowball vs Avalanche (SimulacaoDebtsOutput)."""
        from app.models.schemas import SimulacaoDebtsOutput
        dividas_dict = [
            {
                "nome": d.nome,
                "valor_total": float(d.valor_total),
                "taxa_juros_anual": float(d.taxa_juros_anual),
                "parcela_minima": float(d.parcela_minima),
                "prazo_meses": d.prazo_meses,
            }
            for d in payload.dividas
        ]
        valor_para_dividas = float(payload.salario_mensal - payload.gastos_fixos_mensais)
        if not dividas_dict:
            return SimulacaoDebtsOutput(
                recomendada="avalanche",
                snowball=EstrategiaResult(total_juros=0, meses_ate_quitar=0, cronograma_resumo=[], cronograma=[]),
                avalanche=EstrategiaResult(total_juros=0, meses_ate_quitar=0, cronograma_resumo=[], cronograma=[]),
            )
        comp = comparar_estrategias(dividas_dict, valor_para_dividas)
        return SimulacaoDebtsOutput(
            recomendada=comp["recomendada"],
            snowball=EstrategiaResult(
                total_juros=comp["snowball"]["total_juros"],
                meses_ate_quitar=comp["snowball"]["meses_ate_quitar"],
                cronograma_resumo=comp["snowball"]["cronograma_resumo"],
                cronograma=comp["snowball"]["cronograma"],
            ),
            avalanche=EstrategiaResult(
                total_juros=comp["avalanche"]["total_juros"],
                meses_ate_quitar=comp["avalanche"]["meses_ate_quitar"],
                cronograma_resumo=comp["avalanche"]["cronograma_resumo"],
                cronograma=comp["avalanche"]["cronograma"],
            ),
        )
