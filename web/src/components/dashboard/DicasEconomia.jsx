import { useMemo } from 'react'

// Aproximação: valor futuro de aportes mensais com juros compostos
// FV = PMT * (((1 + r)^n - 1) / r), r = taxa mensal
function valorFuturoAportes(aporteMensal, taxaAnual, anos) {
  if (aporteMensal <= 0 || anos <= 0) return 0
  const n = anos * 12
  const r = (1 + taxaAnual) ** (1 / 12) - 1
  if (Math.abs(r) < 1e-9) return aporteMensal * n
  return aporteMensal * ((1 + r) ** n - 1) / r
}

export default function DicasEconomia({ resultado, payload, formatMoney }) {
  const dicas = useMemo(() => {
    const lista = []
    const salario = Number(payload?.salario_mensal) || 0
    const gastos = Number(payload?.gastos_fixos_mensais) || 0
    const investir = Number(payload?.valor_investir) || 0
    const dividas = payload?.dividas || []
    const ed = resultado?.estrategia_dividas

    // 1. Economia com a estratégia recomendada
    if (ed) {
      const rec = ed.recomendada === 'avalanche' ? ed.avalanche : ed.snowball
      const outra = ed.recomendada === 'avalanche' ? ed.snowball : ed.avalanche
      const economia = Math.max(0, (outra?.total_juros ?? 0) - (rec?.total_juros ?? 0))
      if (economia > 0) {
        lista.push({
          tipo: 'economia',
          titulo: 'Economia com a estratégia recomendada',
          texto: `Seguir a estratégia ${ed.recomendada === 'avalanche' ? 'Avalanche' : 'Snowball'} em vez da outra pode economizar ${formatMoney(economia)} em juros. Vale a pena manter o foco nas dívidas na ordem indicada.`,
        })
      }
    }

    // 2. Reserva de emergência
    if (gastos > 0) {
      const tresMeses = gastos * 3
      const seisMeses = gastos * 6
      lista.push({
        tipo: 'reserva',
        titulo: 'Reserva de emergência',
        texto: `O ideal é ter de 3 a 6 meses de gastos guardados. Com seus gastos atuais, isso seria entre ${formatMoney(tresMeses)} e ${formatMoney(seisMeses)}. Priorize essa reserva em aplicações de liquidez diária.`,
      })
    }

    // 3. Impacto de aumentar o aporte
    if (investir >= 0 && salario > gastos) {
      const sobra = salario - gastos - (dividas.reduce((s, d) => s + (Number(d.parcela_minima) || 0), 0))
      if (sobra > 100) {
        const mais100 = valorFuturoAportes(100, 0.10, 20)
        lista.push({
          tipo: 'aporte',
          titulo: 'Pequeno aumento no aporte faz diferença',
          texto: `Se você conseguir investir mais R$ 100 por mês (além dos R$ ${investir.toFixed(0)} atuais), em 20 anos isso pode representar cerca de ${formatMoney(mais100)} a mais no patrimônio (considerando retorno médio de 10% a.a.).`,
        })
      }
    }

    // 4. Dívida com maior taxa
    if (dividas.length > 0) {
      const maiorTaxa = dividas.reduce((best, d) => {
        const t = Number(d.taxa_juros_anual) || 0
        return !best || t > Number(best.taxa_juros_anual) ? d : best
      }, null)
      if (maiorTaxa && Number(maiorTaxa.taxa_juros_anual) >= 0.15) {
        const pct = (Number(maiorTaxa.taxa_juros_anual) * 100).toFixed(1)
        lista.push({
          tipo: 'divida',
          titulo: 'Atenção à dívida mais cara',
          texto: `"${maiorTaxa.nome}" tem taxa de ${pct}% ao ano. Quitar essa dívida primeiro (estratégia Avalanche) reduz o total de juros que você paga.`,
        })
      }
    }

    // 5. Manter investimento após quitar dívidas
    if (dividas.length > 0 && investir > 0) {
      const meses = ed?.recomendada === 'avalanche' ? ed.avalanche?.meses_ate_quitar : ed?.snowball?.meses_ate_quitar
      if (meses > 0) {
        lista.push({
          tipo: 'habito',
          titulo: 'Não pare de investir depois de quitar as dívidas',
          texto: `Quando terminar de quitar as dívidas (em cerca de ${meses} meses), mantenha ou aumente o valor que você já investe (${formatMoney(investir)}/mês). Assim o patrimônio continua crescendo.`,
        })
      }
    }

    return lista
  }, [resultado, payload, formatMoney])

  if (dicas.length === 0) return null

  return (
    <section className="bg-surface-card rounded-xl border border-surface-border shadow-card p-6">
      <h3 className="text-lg font-semibold text-text-primary mb-1">Dicas para você</h3>
      <p className="text-sm text-text-secondary mb-4">Recomendações práticas com base no seu cenário</p>
      <ul className="space-y-4">
        {dicas.map((d, i) => (
          <li key={i} className="flex gap-3">
            <span className="flex-shrink-0 w-8 h-8 rounded-full bg-accent-light text-accent-dark flex items-center justify-center text-sm font-semibold">
              {i + 1}
            </span>
            <div>
              <p className="font-medium text-text-primary text-sm">{d.titulo}</p>
              <p className="text-sm text-text-secondary mt-0.5 leading-relaxed">{d.texto}</p>
            </div>
          </li>
        ))}
      </ul>
    </section>
  )
}
