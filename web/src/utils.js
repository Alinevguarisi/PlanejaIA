function formatarMoeda(valor) {
  if (valor == null || Number.isNaN(Number(valor))) return 'R$ 0,00'
  return new Intl.NumberFormat('pt-BR', {
    style: 'currency',
    currency: 'BRL',
    minimumFractionDigits: 0,
    maximumFractionDigits: 0,
  }).format(Number(valor))
}

function formatarMoedaDecimal(valor) {
  if (valor == null || Number.isNaN(Number(valor))) return 'R$ 0,00'
  return new Intl.NumberFormat('pt-BR', {
    style: 'currency',
    currency: 'BRL',
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  }).format(Number(valor))
}

export { formatarMoeda, formatarMoedaDecimal }
