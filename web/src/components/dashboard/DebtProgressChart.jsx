import { useMemo } from 'react'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'

export default function DebtProgressChart({ amortizacao, formatMoney }) {
  const meses = amortizacao?.meses || []
  const data = useMemo(() => {
    return meses.map((m) => {
      const totalSaldo = (m.dividas || []).reduce((s, d) => s + (Number(d.saldo_restante) || 0), 0)
      return { mes: m.mes, saldo: Math.round(totalSaldo * 100) / 100, label: `Mês ${m.mes}` }
    })
  }, [meses])

  if (data.length === 0) return null

  return (
    <section className="bg-surface-card rounded-xl border border-surface-border shadow-card p-6">
      <h3 className="text-sm font-medium text-text-secondary mb-4">Progresso de quitação das dívidas</h3>
      <p className="text-xs text-text-muted mb-4">Evolução do saldo devedor total ao longo dos meses</p>
      <div className="h-64 md:h-72">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data} margin={{ top: 5, right: 10, left: 0, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#E5E7EB" />
            <XAxis dataKey="mes" tick={{ fontSize: 12 }} tickFormatter={(v) => `M${v}`} />
            <YAxis tick={{ fontSize: 12 }} tickFormatter={(v) => `${(v / 1000).toFixed(0)}k`} />
            <Tooltip
              formatter={(value) => [formatMoney(value), 'Saldo devedor']}
              labelFormatter={(_, payload) => payload?.[0]?.payload?.label}
            />
            <Line type="monotone" dataKey="saldo" stroke="#059669" strokeWidth={2} dot={false} name="Saldo devedor" />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </section>
  )
}
