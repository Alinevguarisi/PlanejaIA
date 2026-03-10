export default function ExplanationSection({ texto }) {
  if (!texto?.trim()) return null

  return (
    <section className="bg-surface-card rounded-xl border border-surface-border shadow-card p-6">
      <h3 className="text-lg font-semibold text-text-primary mb-2">Seu plano financeiro explicado</h3>
      <p className="text-sm text-text-secondary leading-relaxed whitespace-pre-line">{texto}</p>
    </section>
  )
}
