export default function ScenarioComparison({ projecao, formatMoney }) {
  const c = projecao?.cenario_conservador
  const m = projecao?.cenario_moderado
  const a = projecao?.cenario_arrojado
  if (!c || !m || !a) return null

  const cenarios = [
    { nome: 'Conservador', desc: 'Maior parte em renda fixa', ...c, cor: 'bg-gray-200 text-gray-800' },
    { nome: 'Moderado', desc: 'Equilíbrio entre RF e RV', ...m, cor: 'bg-accent-light text-accent-dark' },
    { nome: 'Arrojado', desc: 'Maior exposição à renda variável', ...a, cor: 'bg-blue-100 text-blue-800' },
  ]

  return (
    <section className="bg-surface-card rounded-xl border border-surface-border shadow-card p-6">
      <h3 className="text-sm font-medium text-text-secondary mb-4">Simulação de cenários</h3>
      <p className="text-xs text-text-muted mb-4">Comparação entre cenário conservador, moderado e arrojado</p>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {cenarios.map((s) => (
          <div key={s.nome} className={`rounded-lg p-4 ${s.cor}`}>
            <p className="font-semibold text-sm">{s.nome}</p>
            <p className="text-xs opacity-90 mb-3">{s.desc}</p>
            <div className="space-y-1 text-sm">
              <p><span className="opacity-75">5 anos:</span> {formatMoney(s.ano_5)}</p>
              <p><span className="opacity-75">10 anos:</span> {formatMoney(s.ano_10)}</p>
              <p><span className="opacity-75">20 anos:</span> {formatMoney(s.ano_20)}</p>
            </div>
          </div>
        ))}
      </div>
    </section>
  )
}
