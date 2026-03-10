import { useState } from 'react'

const PERFIS = [
  { value: 'conservador', label: 'Conservador' },
  { value: 'moderado', label: 'Moderado' },
  { value: 'arrojado', label: 'Arrojado' },
]

const payloadInicial = {
  salario_mensal: 8000,
  gastos_fixos_mensais: 3500,
  valor_investir: 500,
  perfil_risco: 'moderado',
  dividas: [
    { nome: 'Cartão de crédito', valor_total: 15000, taxa_juros_anual: 0.1899, parcela_minima: 450, prazo_meses: 48 },
    { nome: 'Empréstimo pessoal', valor_total: 10000, taxa_juros_anual: 0.0299, parcela_minima: 350, prazo_meses: 36 },
  ],
}

export default function SimulacaoForm({ onSubmit, loading, error }) {
  const [salario, setSalario] = useState(payloadInicial.salario_mensal)
  const [gastos, setGastos] = useState(payloadInicial.gastos_fixos_mensais)
  const [investir, setInvestir] = useState(payloadInicial.valor_investir)
  const [perfil, setPerfil] = useState(payloadInicial.perfil_risco)
  const [dividas, setDividas] = useState(payloadInicial.dividas)

  function addDivida() {
    setDividas([...dividas, { nome: '', valor_total: 0, taxa_juros_anual: 0, parcela_minima: 0, prazo_meses: 36 }])
  }

  function removeDivida(i) {
    setDividas(dividas.filter((_, j) => j !== i))
  }

  function updateDivida(i, field, value) {
    const next = [...dividas]
    next[i] = { ...next[i], [field]: field === 'nome' ? value : Number(value) || 0 }
    setDividas(next)
  }

  function handleSubmit(e) {
    e.preventDefault()
    const payload = {
      salario_mensal: Number(salario) || 0,
      gastos_fixos_mensais: Number(gastos) || 0,
      valor_investir: Number(investir) || 0,
      perfil_risco: perfil,
      dividas: dividas
        .filter((d) => d.nome.trim() && Number(d.valor_total) > 0)
        .map((d) => ({
          nome: d.nome.trim(),
          valor_total: Number(d.valor_total),
          taxa_juros_anual: Number(d.taxa_juros_anual),
          parcela_minima: Number(d.parcela_minima),
          prazo_meses: Number(d.prazo_meses) || 36,
        })),
    }
    onSubmit(payload)
  }

  return (
    <section className="bg-surface-card rounded-xl border border-surface-border shadow-card p-6">
      <h2 className="text-lg font-semibold text-text-primary mb-4">Dados para simulação</h2>
      <form onSubmit={handleSubmit} className="space-y-5">
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <label className="block">
            <span className="text-sm text-text-secondary">Salário mensal (R$)</span>
            <input
              type="number"
              step="0.01"
              value={salario}
              onChange={(e) => setSalario(e.target.value)}
              className="mt-1 w-full rounded-lg border border-surface-border px-3 py-2 text-text-primary focus:ring-2 focus:ring-accent-primary focus:border-accent-primary"
            />
          </label>
          <label className="block">
            <span className="text-sm text-text-secondary">Gastos fixos (R$)</span>
            <input
              type="number"
              step="0.01"
              value={gastos}
              onChange={(e) => setGastos(e.target.value)}
              className="mt-1 w-full rounded-lg border border-surface-border px-3 py-2 text-text-primary focus:ring-2 focus:ring-accent-primary focus:border-accent-primary"
            />
          </label>
          <label className="block">
            <span className="text-sm text-text-secondary">Valor para investir (R$)</span>
            <input
              type="number"
              step="0.01"
              value={investir}
              onChange={(e) => setInvestir(e.target.value)}
              className="mt-1 w-full rounded-lg border border-surface-border px-3 py-2 text-text-primary focus:ring-2 focus:ring-accent-primary focus:border-accent-primary"
            />
          </label>
          <label className="block">
            <span className="text-sm text-text-secondary">Perfil de risco</span>
            <select
              value={perfil}
              onChange={(e) => setPerfil(e.target.value)}
              className="mt-1 w-full rounded-lg border border-surface-border px-3 py-2 text-text-primary focus:ring-2 focus:ring-accent-primary focus:border-accent-primary"
            >
              {PERFIS.map((p) => (
                <option key={p.value} value={p.value}>{p.label}</option>
              ))}
            </select>
          </label>
        </div>

        <div>
          <div className="flex items-center justify-between mb-2">
            <span className="text-sm text-text-secondary">Dívidas</span>
            <button
              type="button"
              onClick={addDivida}
              className="text-sm text-accent-primary hover:text-accent-dark font-medium"
            >
              + Adicionar dívida
            </button>
          </div>
          <div className="space-y-3">
            {dividas.map((d, i) => (
              <div key={i} className="grid grid-cols-2 sm:grid-cols-6 gap-2 items-end p-3 rounded-lg bg-surface border border-surface-border">
                <input
                  placeholder="Nome"
                  value={d.nome}
                  onChange={(e) => updateDivida(i, 'nome', e.target.value)}
                  className="col-span-2 rounded border border-surface-border px-2 py-1.5 text-sm"
                />
                <input type="number" step="0.01" placeholder="Valor" value={d.valor_total || ''} onChange={(e) => updateDivida(i, 'valor_total', e.target.value)} className="rounded border border-surface-border px-2 py-1.5 text-sm" />
                <input type="number" step="0.0001" placeholder="Taxa anual" value={d.taxa_juros_anual || ''} onChange={(e) => updateDivida(i, 'taxa_juros_anual', e.target.value)} className="rounded border border-surface-border px-2 py-1.5 text-sm" />
                <input type="number" step="0.01" placeholder="Parcela mín." value={d.parcela_minima || ''} onChange={(e) => updateDivida(i, 'parcela_minima', e.target.value)} className="rounded border border-surface-border px-2 py-1.5 text-sm" />
                <div className="flex gap-1">
                  <input type="number" placeholder="Meses" value={d.prazo_meses || ''} onChange={(e) => updateDivida(i, 'prazo_meses', e.target.value)} className="rounded border border-surface-border px-2 py-1.5 text-sm flex-1" />
                  <button type="button" onClick={() => removeDivida(i)} className="text-text-muted hover:text-red-600 px-2">×</button>
                </div>
              </div>
            ))}
          </div>
        </div>

        {error && <p className="text-sm text-red-600">{error}</p>}
        <button
          type="submit"
          disabled={loading}
          className="w-full sm:w-auto px-6 py-3 bg-accent-primary text-white font-medium rounded-lg hover:bg-accent-dark disabled:opacity-60 transition-colors"
        >
          {loading ? 'Calculando...' : 'Ver meu plano'}
        </button>
      </form>
    </section>
  )
}
