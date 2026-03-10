export default function SummaryCards({ salario, totalDividas, valorInvestir, patrimonioProjetado, formatMoney }) {
  const cards = [
    { label: 'Salário mensal', value: formatMoney(salario), sub: 'líquido' },
    { label: 'Total de dívidas', value: formatMoney(totalDividas), sub: 'saldo devedor' },
    { label: 'Valor para investir', value: formatMoney(valorInvestir), sub: 'por mês' },
    { label: 'Patrimônio projetado', value: formatMoney(patrimonioProjetado), sub: 'em 20 anos (cenário moderado)' },
  ]

  return (
    <section>
      <h3 className="text-sm font-medium text-text-secondary mb-3">Resumo</h3>
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {cards.map((c) => (
          <div
            key={c.label}
            className="bg-surface-card rounded-xl border border-surface-border shadow-card p-4 hover:shadow-cardHover transition-shadow"
          >
            <p className="text-xs text-text-muted uppercase tracking-wide">{c.label}</p>
            <p className="text-xl font-semibold text-text-primary mt-1">{c.value}</p>
            {c.sub && <p className="text-xs text-text-secondary mt-0.5">{c.sub}</p>}
          </div>
        ))}
      </div>
    </section>
  )
}
