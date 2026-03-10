import SummaryCards from './dashboard/SummaryCards'
import PlanCard from './dashboard/PlanCard'
import BudgetPieChart from './dashboard/BudgetPieChart'
import DebtProgressChart from './dashboard/DebtProgressChart'
import WealthProjectionChart from './dashboard/WealthProjectionChart'
import ScenarioComparison from './dashboard/ScenarioComparison'
import DicasEconomia from './dashboard/DicasEconomia'
import InsightsIA from './dashboard/InsightsIA'
import ExplanationSection from './dashboard/ExplanationSection'

function formatMoney(value) {
  return new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL', maximumFractionDigits: 0 }).format(value ?? 0)
}

export default function Dashboard({ resultado, payload, onNovaSimulacao }) {
  const totalDividas = (payload?.dividas || []).reduce((s, d) => s + (Number(d.valor_total) || 0), 0)
  const proj = resultado?.projecao_patrimonial
  const patrimonioProjetado = proj?.cenario_moderado?.ano_20 ?? proj?.cenario_conservador?.ano_20 ?? 0

  return (
    <div className="space-y-8">
      <div className="flex justify-between items-center">
        <h2 className="text-xl font-semibold text-text-primary">Seu plano financeiro</h2>
        <button
          type="button"
          onClick={onNovaSimulacao}
          className="text-sm text-accent-primary hover:text-accent-dark font-medium"
        >
          Nova simulação
        </button>
      </div>

      <SummaryCards
        salario={payload?.salario_mensal}
        totalDividas={totalDividas}
        valorInvestir={payload?.valor_investir}
        patrimonioProjetado={patrimonioProjetado}
        formatMoney={formatMoney}
      />

      <BudgetPieChart payload={payload} formatMoney={formatMoney} />

      <PlanCard resultado={resultado} formatMoney={formatMoney} />

      <InsightsIA resultado={resultado} payload={payload} formatMoney={formatMoney} />

      <DicasEconomia resultado={resultado} payload={payload} formatMoney={formatMoney} />

      {resultado?.amortizacao_detalhada?.meses?.length > 0 && (
        <DebtProgressChart amortizacao={resultado.amortizacao_detalhada} formatMoney={formatMoney} />
      )}

      {proj && (
        <>
          <WealthProjectionChart projecao={proj} formatMoney={formatMoney} />
          <ScenarioComparison projecao={proj} formatMoney={formatMoney} />
        </>
      )}

      {resultado?.explicacao && (
        <ExplanationSection texto={resultado.explicacao} />
      )}
    </div>
  )
}
