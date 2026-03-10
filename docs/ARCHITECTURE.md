# PlanejaIA — Arquitetura Fase 1 (MVP)

## 1. Visão geral da arquitetura

O sistema segue uma **arquitetura em camadas** com separação clara de responsabilidades, adequada a sistemas financeiros que exigem rastreabilidade, testabilidade e evolução controlada.

### Princípios

- **Backend único**: API REST em Python (FastAPI) como único ponto de entrada para lógica de negócio e cálculos.
- **Motor financeiro manual**: Todos os cálculos (juros compostos, amortização, Snowball/Avalanche, Monte Carlo) são implementados no próprio projeto, sem bibliotecas de simulação financeira prontas.
- **Persistência opcional no MVP**: PostgreSQL para cenários, simulações e histórico; o motor pode ser usado sem banco para respostas stateless.
- **Stateless por requisição**: Cada simulação pode ser executada sem estado prévio; o banco guarda apenas histórico e cenários salvos.

### Camadas

| Camada      | Responsabilidade |
|------------|-------------------|
| **Routes** | Validação de entrada (Pydantic), roteamento HTTP, formatação de resposta. |
| **Services** | Orquestração: chama domain + motor financeiro, monta cenários, aplica perfil de risco. |
| **Domain** | Regras de negócio puras (ex.: validar parcela mínima, definir ordem de quitação). |
| **Models** | Entidades de domínio e DTOs; contratos de dados para API e persistência. |
| **Engine** | Cálculos numéricos: juros compostos, amortização, Snowball, Avalanche, Monte Carlo. |
| **Repository** | Acesso a dados (PostgreSQL); abstração para persistência de cenários/simulações. |

---

## 2. Diagrama conceitual (texto)

```
                    ┌─────────────────────────────────────────────────────────┐
                    │                      CLIENTE (Frontend/API Consumer)     │
                    └────────────────────────────┬────────────────────────────┘
                                                 │ HTTP/JSON
                                                 ▼
┌────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    FASTAPI (Routes)                                          │
│  POST /simulacao/completa    POST /simulacao/debts    GET /cenarios/:id    POST /cenarios   │
└────────────────────────────┬───────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    SERVICES                                                  │
│  SimulacaoService → orquestra motor + domain; monta resposta (dívidas + investimento + texto) │
│  CenarioService   → CRUD de cenários salvos                                                  │
└──────────┬─────────────────────────────────────┬────────────────────────────────────────────┘
           │                                      │
           ▼                                      ▼
┌──────────────────────────────┐    ┌─────────────────────────────────────────────────────────┐
│  DOMAIN                      │    │  MOTOR FINANCEIRO (engine/)                              │
│  - Validar regras            │    │  - compound_interest.py  (aportes mensais, juros compostos)│
│  - Ordem Snowball/Avalanche  │    │  - amortization.py      (parcela, saldo, prazo)          │
│  - Perfil de risco → % RF/RV │    │  - debt_strategies.py   (Snowball vs Avalanche)          │
└──────────────────────────────┘    │  - monte_carlo.py       (simulação de cenários de risco) │
                                    └─────────────────────────────────────────────────────────┘
           │                                      │
           └──────────────────┬───────────────────┘
                              ▼
┌────────────────────────────────────────────────────────────────────────────────────────────┐
│  REPOSITORY (opcional no MVP para “simular e esquecer”)                                      │
│  - Salvar/recuperar Cenario, SimulacaoResult                                                                 │
└────────────────────────────┬───────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌────────────────────────────────────────────────────────────────────────────────────────────┐
│  POSTGRESQL                                                                                  │
│  cenarios, simulacoes, usuario (futuro)                                                      │
└────────────────────────────────────────────────────────────────────────────────────────────┘
```

**Fluxo típico (simulação completa):**

1. Cliente envia `POST /simulacao/completa` com salário, dívidas, gastos fixos, valor para investir, perfil de risco.
2. **Routes** validam payload (Pydantic) e chamam **SimulacaoService.simular_completo()**.
3. **SimulacaoService**:
   - Chama **engine** para Snowball e Avalanche (amortização mês a mês).
   - Chama **engine** para projeção de investimento (5/10/20 anos) com juros compostos e, se desejado, Monte Carlo.
   - Usa **domain** para escolher % renda fixa vs renda variável conforme perfil.
   - Monta texto explicativo da estratégia recomendada.
4. Resposta JSON: estratégia de dívidas, tabela amortização, projeção patrimonial, comparação cenários, explicação.

---

## 3. Estrutura de pastas do projeto

```
PlanejaIA/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI app, lifespan
│   ├── config.py               # Settings (DB, env)
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── simulacao.py    # POST /simulacao/completa, /simulacao/debts
│   │   │   └── cenarios.py     # CRUD cenários
│   │   └── deps.py             # Injeção de dependências (services, db)
│   │
│   ├── domain/
│   │   ├── __init__.py
│   │   ├── risk_profile.py     # Perfil → % RF/RV, descrição
│   │   └── validation.py      # Regras: parcela mínima, valores positivos
│   │
│   ├── engine/
│   │   ├── __init__.py
│   │   ├── compound_interest.py   # Juros compostos com aportes mensais
│   │   ├── amortization.py        # Amortização (parcela, saldo devedor)
│   │   ├── debt_strategies.py     # Snowball vs Avalanche (ordem + cronograma)
│   │   └── monte_carlo.py         # Simulação Monte Carlo simplificada
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── schemas.py          # Pydantic: request/response (DTOs)
│   │   └── db_models.py        # SQLAlchemy (Cenario, Simulacao, etc.)
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── simulacao_service.py
│   │   └── cenario_service.py
│   │
│   └── repository/
│       ├── __init__.py
│       └── cenario_repository.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py             # Fixtures (client, db, payloads)
│   ├── unit/
│   │   ├── engine/
│   │   │   ├── test_compound_interest.py
│   │   │   ├── test_amortization.py
│   │   │   ├── test_debt_strategies.py
│   │   │   └── test_monte_carlo.py
│   │   └── domain/
│   │       └── test_risk_profile.py
│   └── api/
│       └── test_simulacao_routes.py
│
├── migrations/                 # Alembic (PostgreSQL)
│   └── versions/
├── docs/
│   ├── ARCHITECTURE.md         # Este arquivo
│   ├── API.md                  # Endpoints e payloads
│   └── DATABASE.md             # Modelagem e scripts
│
├── scripts/
│   └── init_db.py              # Cria tabelas (dev)
│
├── .env.example
├── requirements.txt
├── pyproject.toml              # opcional (lint, pytest)
└── README.md
```

---

## 4. Modelagem de banco de dados (PostgreSQL)

### Entidades

- **cenarios**: Cenário de entrada salvo (salário, dívidas, gastos, investimento, perfil).
- **simulacoes**: Resultado de uma simulação (payload de saída resumido + referência ao cenário).
- **usuarios** (futuro): Para multi-tenancy; no MVP pode ser opcional ou um único “anon”).

### Diagrama ER (texto)

```
usuarios (futuro)
  id UUID PK
  email, created_at

cenarios
  id UUID PK
  usuario_id UUID FK (nullable no MVP)
  nome VARCHAR(200)
  salario_mensal DECIMAL(15,2)
  gastos_fixos_mensais DECIMAL(15,2)
  valor_investir DECIMAL(15,2)
  perfil_risco VARCHAR(20)   -- conservador | moderado | arrojado
  payload_entrada JSONB      -- snapshot completo do request
  created_at TIMESTAMPTZ

dividas (opcional: normalizado)
  id UUID PK
  cenario_id UUID FK
  nome VARCHAR(100)
  valor_total DECIMAL(15,2)
  taxa_juros_anual DECIMAL(8,4)
  parcela_minima DECIMAL(15,2)
  prazo_meses INT

simulacoes
  id UUID PK
  cenario_id UUID FK
  estrategia_recomendada VARCHAR(20)   -- snowball | avalanche
  resumo JSONB                          -- totais, prazos, economia
  amortizacao_json JSONB                -- tabela mês a mês (amostra ou completa)
  projecao_5_10_20 JSONB                -- patrimônio 5, 10, 20 anos
  explicacao_texto TEXT
  created_at TIMESTAMPTZ
```

No MVP, **payload_entrada** em `cenarios` pode armazenar a lista de dívidas em JSON para evitar criar tabela `dividas` logo na Fase 1; a normalização em `dividas` fica como melhoria futura.

### Índices sugeridos

- `cenarios(usuario_id, created_at DESC)`
- `simulacoes(cenario_id)`

---

## 5. Implementação detalhada do motor financeiro

### 5.1 Juros compostos com aportes mensais

- **Fórmula** (aproximação mensal): a cada mês `t`:
  - `Patrimônio(t) = Patrimônio(t-1) * (1 + i_m) + Aporte(t)`
  - `i_m = (1 + i_a)^(1/12) - 1` (taxa anual `i_a` convertida para mensal).
- Entrada: valor inicial, aporte mensal fixo, taxa de juros anual, número de meses.
- Saída: lista de valores mês a mês (e valor final).

### 5.2 Amortização (uma dívida)

- Sistema: **price** (parcela fixa) ou **sac** (amortização constante). No MVP usa-se **Price**.
- Dado: saldo inicial `PV`, taxa mensal `i_m`, prazo `n` meses.
- Parcela fixa: `PMT = PV * i_m * (1+i_m)^n / ((1+i_m)^n - 1)`.
- Para cada mês: juros = saldo × i_m; amortização = PMT - juros; novo saldo = saldo - amortização.

### 5.3 Snowball vs Avalanche

- **Avalanche**: ordenar dívidas por **taxa de juros (maior primeiro)**. Pagar mínimo em todas; aplicar o excedente na dívida mais cara.
- **Snowball**: ordenar por **saldo (menor primeiro)**. Pagar mínimo em todas; excedente na menor dívida.
- Para ambas: entrada = lista de dívidas (valor, taxa, parcela mínima, prazo), valor total disponível para dívidas por mês.
- Algoritmo iterativo mês a mês até todas zeradas: aplicar mínimos, depois excedente na “dívida alvo” da estratégia; quando uma quita, redirecionar para a próxima.
- Saída: cronograma mês a mês (por dívida: parcela paga, juros, saldo restante), totais de juros pagos e mês de quitação.

### 5.4 Monte Carlo simplificado (risco)

- Objetivo: variar retorno anual (ex.: média e desvio) para refletir incerteza (especialmente em RV).
- Entrada: valor inicial, aporte mensal, anos, média e desvio do retorno anual (por perfil).
- Processo: N iterações (ex.: 1000). Em cada uma, para cada ano sorteia um retorno da distribuição (normal ou log-normal); aplica juros compostos com aportes.
- Saída: percentis (ex.: 5%, 50%, 95%) do patrimônio final e, opcionalmente, curvas por ano.

---

## 6. Pseudocódigo e código exemplo

Ver arquivos em `app/engine/` e `app/api/routes/simulacao.py`. Resumo em pseudocódigo:

### Juros compostos (aportes mensais)

```
função projecao_patrimonial(valor_inicial, aporte_mensal, taxa_anual, meses):
  i_m = (1 + taxa_anual)^(1/12) - 1
  patrimonio = valor_inicial
  serie = [patrimonio]
  para t de 1 até meses:
    patrimonio = patrimonio * (1 + i_m) + aporte_mensal
    serie.append(patrimonio)
  retornar serie
```

### Amortização Price (uma dívida)

```
função amortizacao_price(PV, taxa_anual, n_meses):
  i_m = taxa_anual / 12   # aproximação simples; ou (1+taxa_anual)^(1/12)-1
  PMT = PV * i_m * (1+i_m)^n_meses / ((1+i_m)^n_meses - 1)
  saldo = PV
  cronograma = []
  para m de 1 até n_meses:
    juros = saldo * i_m
    amort = PMT - juros
    saldo = saldo - amort
    cronograma.append({mes: m, parcela: PMT, juros, amortizacao: amort, saldo_restante: saldo})
  retornar cronograma, PMT
```

### Avalanche (ordem e excedente)

```
função avalanche(dividas, valor_disponivel_mensal):
  ordenar dividas por taxa_juros_anual DESC
  cronograma_geral = simular_mes_a_mes(dividas, valor_disponivel_mensal, ordem=dividas_ordenadas)
  retornar cronograma_geral, total_juros, meses_total
```

### Snowball

```
função snowball(dividas, valor_disponivel_mensal):
  ordenar dividas por valor_total ASC
  cronograma_geral = simular_mes_a_mes(dividas, valor_disponivel_mensal, ordem=dividas_ordenadas)
  retornar cronograma_geral, total_juros, meses_total
```

---

## 7. Estratégia de validação e testes

### Unitários (motor e domain)

- **compound_interest**: dado valor inicial 0, aporte 100, taxa 12% a.a., 12 meses → valor final conhecido (calculado à mão ou planilha); edge cases: 0 meses, taxa 0.
- **amortization**: uma dívida com PV, taxa e n fixos → soma das amortizações = PV; última parcela deixa saldo 0; juros totais conferidos.
- **debt_strategies**: lista de 2–3 dívidas com valores/taxas conhecidos → Avalanche deve dar total de juros menor ou igual ao Snowball (em geral menor); ordem das quitações diferente.
- **monte_carlo**: seed fixo → percentis reprodutíveis; média das trajetórias próxima do cenário determinístico.
- **risk_profile**: dado perfil "conservador" → % RF alta (ex.: 80); "arrojado" → % RV alta.

### Integração (API)

- `POST /simulacao/completa` com payload mínimo válido → 200, JSON com chaves `estrategia_dividas`, `amortizacao`, `projecao_patrimonial`, `explicacao`.
- Payload inválido (valor negativo, taxa fora do range) → 422.
- `GET /cenarios/:id` com id inexistente → 404.

### Ferramentas

- **pytest** + **pytest-asyncio** para testes assíncronos das rotas.
- **httpx** (TestClient do FastAPI) para chamadas à API.
- Fixtures em `conftest.py`: client, payload padrão, db em memória ou container PostgreSQL.

---

## 8. Melhorias futuras para escalar o produto

- **Multi-tenancy**: tabela `usuarios`, autenticação (JWT/OAuth), cenários e simulações por usuário.
- **Front-end**: SPA (React/Vue) consome a API; onboarding guiado e relatórios visuais.
- **Recomendações com IA**: uso de LLM para gerar texto explicativo mais rico; embeddings de cenários para “cenários similares”.
- **Dívidas normalizadas**: tabela `dividas` com FKs; versionamento de cenários.
- **Cache**: Redis para respostas de simulação idênticas (hash do payload).
- **Filas**: simulações pesadas (Monte Carlo com muitos anos/iterações) em worker (Celery/RQ); polling ou WebSocket para resultado.
- **Auditoria**: log de todas as entradas/saídas do motor para conformidade e suporte.
- **Internacionalização**: moeda e locale configuráveis; taxas e regras por país.
- **OpenAPI e documentação**: descrição completa dos endpoints e exemplos no Swagger/ReDoc (FastAPI já gera).

---

*Documento gerado para o MVP técnico do PlanejaIA — Fase 1.*
