export default function PlanCard({ resultado, formatMoney }) {
  const ed = resultado?.estrategia_dividas
  if (!ed) return null

  const recomendada = ed.recomendada === 'avalanche' ? ed.avalanche : ed.snowball
  const outra = ed.recomendada === 'avalanche' ? ed.snowball : ed.avalanche
  const economiaJuros = Math.max(0, (outra?.total_juros ?? 0) - (recomendada?.total_juros ?? 0))
  const nomeEstrategia = ed.recomendada === 'avalanche' ? 'Avalanche' : 'Snowball'

  return (
    <section className="bg-accent-light/50 rounded-xl border border-accent-primary/20 p-6">
      <h3 className="text-sm font-medium text-accent-dark mb-2">Plano financeiro recomendado</h3>
      <p className="text-lg font-semibold text-text-primary">
        Estratégia {nomeEstrategia}
      </p>
      <p className="text-sm text-text-secondary mt-1">
        Priorize {ed.recomendada === 'avalanche' ? 'as dívidas com maior taxa de juros' : 'as dívidas menores primeiro'} para quitar suas dívidas.
      </p>
      <div className="mt-4 grid grid-cols-1 sm:grid-cols-2 gap-4">
        <div>
          <p className="text-xs text-text-muted">Economia estimada em juros</p>
          <p className="text-lg font-semibold text-semantic.success">{formatMoney(economiaJuros)}</p>
        </div>
        <div>
          <p className="text-xs text-text-muted">Tempo previsto para quitar</p>
          <p className="text-lg font-semibold text-text-primary">
            {recomendada?.meses_ate_quitar ?? 0} meses
            {recomendada?.meses_ate_quitar > 0 && (
              <span className="text-text-secondary font-normal"> ({(recomendada.meses_ate_quitar / 12).toFixed(1)} anos)</span>
            )}
          </p>
        </div>
      </div>
    </section>
  )
}
