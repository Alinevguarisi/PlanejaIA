import { useMemo } from 'react'

export default function InsightsIA({ resultado, payload, formatMoney }) {
  const texto = useMemo(() => {
    const partes = []
    const ed = resultado?.estrategia_dividas
    const proj = resultado?.projecao_patrimonial
    const dividas = payload?.dividas || []
    const valorInvestir = Number(payload?.valor_investir) || 0

    // Economia com a estratégia recomendada (priorizar dívida com maior taxa)
    if (ed && dividas.length > 0) {
      const rec = ed.recomendada === 'avalanche' ? ed.avalanche : ed.snowball
      const outra = ed.recomendada === 'avalanche' ? ed.snowball : ed.avalanche
      const economia = Math.max(0, (outra?.total_juros ?? 0) - (rec?.total_juros ?? 0))
      if (economia > 0) {
        partes.push(
          `Com base nas suas informações, priorizar a quitação da dívida com maior taxa de juros permitirá economizar aproximadamente ${formatMoney(economia)} em juros ao longo desse tempo.`
        )
      } else {
        partes.push(
          'Com base nas suas informações, seguir a ordem recomendada de quitação das dívidas é a melhor forma de reduzir o total de juros pagos.'
        )
      }
    }

    // Patrimônio nos próximos 10 anos (investir após quitar ou já investindo)
    if (proj && valorInvestir > 0) {
      const ano10 = proj.cenario_moderado?.ano_10 ?? proj.cenario_conservador?.ano_10
      if (ano10 > 0) {
        const frase = dividas.length > 0
          ? 'Após quitar as dívidas, investir mensalmente pode gerar um patrimônio significativo nos próximos 10 anos'
          : 'Investir mensalmente pode gerar um patrimônio significativo nos próximos 10 anos'
        partes.push(
          `${frase} — na projeção moderada, algo em torno de ${formatMoney(ano10)}.`
        )
      }
    }

    if (partes.length === 0) {
      return 'Preencha os dados e gere sua simulação para ver insights personalizados.'
    }

    return partes.join(' ')
  }, [resultado, payload, formatMoney])

  return (
    <section className="bg-surface-card rounded-xl border border-surface-border shadow-card p-6">
      <h3 className="text-lg font-semibold text-text-primary mb-2">Insights da IA</h3>
      <p className="text-sm text-text-secondary leading-relaxed">{texto}</p>
    </section>
  )
}
