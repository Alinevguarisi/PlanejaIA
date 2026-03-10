import { useMemo } from 'react'
import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer, Legend } from 'recharts'

const CORES = ['#059669', '#D97706', '#0284C7', '#6B7280', '#9CA3AF']

export default function BudgetPieChart({ payload, formatMoney }) {
  const data = useMemo(() => {
    if (!payload) return []
    const salario = Number(payload.salario_mensal) || 0
    const gastos = Number(payload.gastos_fixos_mensais) || 0
    const investir = Number(payload.valor_investir) || 0
    const parcelas = (payload.dividas || []).reduce((s, d) => s + (Number(d.parcela_minima) || 0), 0)
    const totalAlocado = gastos + parcelas + investir
    const disponivel = Math.max(0, salario - totalAlocado)

    const items = [
      { name: 'Gastos fixos', value: gastos },
      { name: 'Parcelas (dívidas)', value: parcelas },
      { name: 'Investimento', value: investir },
      { name: 'Disponível', value: disponivel },
    ].filter((d) => d.value > 0)

    return items.map((d, i) => ({ ...d, color: CORES[i % CORES.length] }))
  }, [payload])

  if (data.length === 0) return null

  return (
    <section className="bg-surface-card rounded-xl border border-surface-border shadow-card p-6">
      <h3 className="text-sm font-medium text-text-secondary mb-4">Para onde vai seu dinheiro</h3>
      <p className="text-xs text-text-muted mb-4">Distribuição mensal do salário (visão geral)</p>
      <div className="h-64 md:h-72">
        <ResponsiveContainer width="100%" height="100%">
          <PieChart>
            <Pie
              data={data}
              cx="50%"
              cy="50%"
              innerRadius={60}
              outerRadius={90}
              paddingAngle={2}
              dataKey="value"
              nameKey="name"
              label={({ percent }) => `${(percent * 100).toFixed(0)}%`}
            >
              {data.map((entry, index) => (
                <Cell key={index} fill={entry.color} />
              ))}
            </Pie>
            <Tooltip formatter={(value) => formatMoney(value)} />
            <Legend />
          </PieChart>
        </ResponsiveContainer>
      </div>
    </section>
  )
}
