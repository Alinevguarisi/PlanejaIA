# Design — PlanejaIA Web

## Checklist de requisitos implementados

| Requisito | Implementação |
|-----------|----------------|
| **Estilo: minimalista** | Tailwind, poucos elementos, sem decoração desnecessária |
| **Profissional** | Inter, hierarquia clara, espaçamento consistente |
| **Fintech moderna** | Cards, verde de confiança, linguagem de produto |
| **Fundo claro** | `#FAFAFA` (bg-surface) |
| **Poucos elementos visuais** | Apenas cards, gráficos e botões essenciais |
| **Tipografia limpa** | Inter, pesos 400/500/600/700 |
| **Layout em cards** | Todas as seções em cards com borda e sombra leve |
| **1. Dashboard principal** | SummaryCards: salário, total dívidas, valor investir, patrimônio projetado |
| **2. Plano recomendado** | PlanCard: estratégia, economia em juros, tempo para quitar |
| **3. Progresso dívidas** | DebtProgressChart: gráfico de linha (saldo x mês) |
| **4. Projeção patrimônio** | WealthProjectionChart: barras 5, 10 e 20 anos |
| **5. Simulação cenários** | ScenarioComparison: conservador, moderado, arrojado |
| **6. Explicação da IA** | ExplanationSection: "Seu plano financeiro explicado" (texto da API) |
| **7. UX responsiva** | Grid adaptativo, ResponsiveContainer nos gráficos |
| **7. Navegação simples** | Formulário → Ver meu plano → Dashboard; botão Nova simulação |
| **7. Seções organizadas** | Ordem fixa: resumo → plano → gráfico dívidas → projeção → cenários → explicação |
| **7. Gráficos claros** | Recharts, tooltips em R$, eixos legíveis |
| **React** | Vite + React 18 |
| **TailwindCSS** | tailwind.config.js com cores e sombras |
| **Recharts** | LineChart (dívidas), BarChart (patrimônio) |

---

## Exemplo de layout do dashboard (ordem visual)

```
┌─────────────────────────────────────────────────────────────────┐
│  PlanejaIA — Seu plano financeiro em um só lugar                 │
├─────────────────────────────────────────────────────────────────┤
│  [ Formulário: salário, gastos, investir, perfil, dívidas ]     │
│  [ Ver meu plano ]                                               │
├─────────────────────────────────────────────────────────────────┤
│  Seu plano financeiro                    [ Nova simulação ]      │
├──────────────┬──────────────┬──────────────┬────────────────────┤
│ Salário      │ Total        │ Valor para   │ Patrimônio          │
│ mensal       │ dívidas      │ investir     │ projetado           │
│ R$ 8.000     │ R$ 25.000    │ R$ 500       │ R$ 420.000 (20 anos)│
├──────────────┴──────────────┴──────────────┴────────────────────┤
│  Plano financeiro recomendado (card destaque verde claro)        │
│  Estratégia Avalanche • Economia R$ X • Prazo Y meses            │
├─────────────────────────────────────────────────────────────────┤
│  Progresso de quitação das dívidas                               │
│  [ Gráfico de linha: saldo devedor x mês ]                       │
├─────────────────────────────────────────────────────────────────┤
│  Projeção de patrimônio                                          │
│  [ Gráfico de barras: 5 / 10 / 20 anos — conservador/moderado/… ] │
├─────────────────────────────────────────────────────────────────┤
│  Simulação de cenários                                           │
│  [ Conservador ]  [ Moderado ]  [ Arrojado ]                     │
│  5/10/20 anos     5/10/20 anos  5/10/20 anos                     │
├─────────────────────────────────────────────────────────────────┤
│  Seu plano financeiro explicado                                  │
│  Texto didático e motivador (retornado pela API)…                │
└─────────────────────────────────────────────────────────────────┘
```

---

## Estrutura de componentes da interface

```
App.jsx
├── Layout.jsx
├── SimulacaoForm.jsx          (entrada: salário, gastos, investir, perfil, dívidas)
└── Dashboard.jsx
    ├── SummaryCards.jsx       (4 cards: salário, dívidas, investir, patrimônio)
    ├── BudgetPieChart.jsx     (gráfico de pizza: para onde vai o dinheiro)
    ├── PlanCard.jsx           (estratégia, economia, prazo)
    ├── InsightsIA.jsx         (Insights da IA — texto gerado com economia em juros + patrimônio em 10 anos)
    ├── DicasEconomia.jsx      (dicas práticas: economia em juros, reserva, aporte, dívida cara)
    ├── DebtProgressChart.jsx  (Recharts LineChart)
    ├── WealthProjectionChart.jsx (Recharts BarChart)
    ├── ScenarioComparison.jsx (3 cards: conservador, moderado, arrojado)
    └── ExplanationSection.jsx ("Seu plano financeiro explicado")
```

---

## Paleta de cores (neutras, fintech)

| Uso            | Cor        | Hex       | Tailwind / Classe      |
|----------------|------------|-----------|-------------------------|
| Fundo da página| Superfície | `#FAFAFA` | `bg-surface`            |
| Cards          | Branco     | `#FFFFFF` | `bg-surface-card`       |
| Borda          | Cinza claro| `#E5E7EB` | `border-surface-border` |
| Texto principal| Quase preto| `#111827` | `text-text-primary`     |
| Texto secundário | Cinza   | `#6B7280` | `text-text-secondary`   |
| Texto suave    | Cinza médio| `#9CA3AF` | `text-text-muted`       |
| Destaque / CTA | Verde      | `#059669` | `accent-primary`        |
| Destaque claro | Verde claro| `#D1FAE5` | `accent-light`          |
| Sucesso        | Verde      | `#059669` | `semantic.success`      |
| Info           | Azul       | `#0284C7` | `semantic.info`        |

## Tipografia

- **Fonte:** Inter (Google Fonts), fallback system-ui.
- Títulos: `font-semibold` (600).
- Corpo: peso normal (400); labels em `text-sm` e `text-text-secondary`.

## Layout

- **Container:** `max-w-6xl mx-auto px-4 py-8`.
- **Cards:** `rounded-xl border border-surface-border shadow-card`, padding `p-4` a `p-6`.
- **Seções:** espaçamento vertical `space-y-8` entre blocos principais.
- **Grid resumo:** 4 colunas em desktop, 2 em tablet, 1 em mobile (`grid-cols-1 sm:grid-cols-2 lg:grid-cols-4`).

## Componentes

1. **SummaryCards** — Quatro cards no topo (salário, dívidas, investimento, patrimônio projetado).
2. **PlanCard** — Card de destaque com estratégia recomendada, economia em juros e prazo.
3. **DebtProgressChart** — Gráfico de linha (Recharts) com evolução do saldo devedor.
4. **WealthProjectionChart** — Barras agrupadas para 5, 10 e 20 anos (conservador, moderado, arrojado).
5. **ScenarioComparison** — Três cards lado a lado com valores por cenário.
6. **ExplanationSection** — Texto “Seu plano financeiro explicado” (resposta da API).

## Experiência do usuário

- Formulário no topo; após “Ver meu plano”, o dashboard é exibido abaixo.
- “Nova simulação” recolhe o resultado e volta ao formulário.
- Gráficos responsivos (`ResponsiveContainer`); tooltips com valores em R$.
- Mensagens de erro da API exibidas abaixo do botão de envio.

## Exemplos de texto ao usuário

- **Título da seção do plano:** “Plano financeiro recomendado”
- **Estratégia:** “Estratégia Avalanche” / “Estratégia Snowball”
- **Descrição:** “Priorize as dívidas com maior taxa de juros para quitar suas dívidas.” ou “Priorize as dívidas menores primeiro para quitar suas dívidas.”
- **Labels dos cards de resumo:** “Salário mensal”, “Total de dívidas”, “Valor para investir”, “Patrimônio projetado” (subtítulo: “em 20 anos (cenário moderado)”)
- **Gráfico dívidas:** “Progresso de quitação das dívidas” / “Evolução do saldo devedor total ao longo dos meses”
- **Gráfico patrimônio:** “Projeção de patrimônio” / “Crescimento estimado em 5, 10 e 20 anos conforme cenário”
- **Cenários:** “Simulação de cenários” / “Conservador — Maior parte em renda fixa” / “Moderado — Equilíbrio entre RF e RV” / “Arrojado — Maior exposição à renda variável”
- **Seção explicativa:** Título “Seu plano financeiro explicado”; corpo = campo `explicacao` da API (texto claro, didático, personalizado ao perfil, sem jargão, objetivo e motivador; explica por que a estratégia foi escolhida, como os investimentos ajudam no longo prazo e o que esperar ao seguir o plano).
