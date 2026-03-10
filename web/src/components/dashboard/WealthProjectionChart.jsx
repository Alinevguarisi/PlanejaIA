import { useMemo } from 'react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts'

export default function WealthProjectionChart({ projecao, formatMoney }) {
  const data = useMemo(() => {
    const c = projecao?.cenario_conservador
    const m = projecao?.cenario_moderado
    const a = projecao?.cenario_arrojado
    if (!c || !m || !a) return []
    return [
      { ano: '5 anos', conservador: c.ano_5, moderado: m.ano_5, arrojado: a.ano_5 },
      { ano: '10 anos', conservador: c.ano_10, moderado: m.ano_10, arrojado: a.ano_10 },
      { ano: '20 anos', conservador: c.ano_20, moderado: m.ano_20, arrojado: a.ano_20 },
    ]
  }, [projecao])

  if (data.length === 0) return null

  return (
    <section className="bg-surface-card rounded-xl border border-surface-border shadow-card p-6">
      <h3 className="text-sm font-medium text-text-secondary mb-4">Projeção de patrimônio</h3>
      <p className="text-xs text-text-muted mb-4">Crescimento estimado em 5, 10 e 20 anos conforme cenário</p>
      <div className="h-64 md:h-72">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={data} margin={{ top: 5, right: 10, left: 0, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#E5E7EB" />
            <XAxis dataKey="ano" tick={{ fontSize: 12 }} />
            <YAxis tick={{ fontSize: 12 }} tickFormatter={(v) => `${(v / 1000).toFixed(0)}k`} />
            <Tooltip formatter={(value) => formatMoney(value)} />
            <Legend />
            <Bar dataKey="conservador" fill="#9CA3AF" name="Conservador" radius={[0, 0, 0, 0]} />
            <Bar dataKey="moderado" fill="#059669" name="Moderado" radius={[0, 0, 0, 0]} />
            <Bar dataKey="arrojado" fill="#0284C7" name="Arrojado" radius={[0, 0, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </section>
  )
}
