# Modelagem e scripts — PostgreSQL

## Modelagem (resumo)

- **cenarios**: id (UUID), nome, salario_mensal, gastos_fixos_mensais, valor_investir, perfil_risco, payload_entrada (JSONB), created_at.
- **simulacoes**: id (UUID), cenario_id (FK), estrategia_recomendada, resumo (JSONB), amortizacao_json (JSONB), projecao_5_10_20 (JSONB), explicacao_texto (TEXT), created_at.

No MVP, dívidas vão dentro de `payload_entrada` em `cenarios`. Tabela `dividas` pode ser adicionada depois.

## Script SQL (criação)

Ver `migrations/versions/` ou `scripts/init_db.py` para criação programática (SQLAlchemy/Alembic). Exemplo DDL:

```sql
CREATE TABLE cenarios (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  nome VARCHAR(200) NOT NULL,
  salario_mensal DECIMAL(15,2) NOT NULL,
  gastos_fixos_mensais DECIMAL(15,2) NOT NULL,
  valor_investir DECIMAL(15,2) NOT NULL,
  perfil_risco VARCHAR(20) NOT NULL,
  payload_entrada JSONB NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE simulacoes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  cenario_id UUID NOT NULL REFERENCES cenarios(id) ON DELETE CASCADE,
  estrategia_recomendada VARCHAR(20) NOT NULL,
  resumo JSONB,
  amortizacao_json JSONB,
  projecao_5_10_20 JSONB,
  explicacao_texto TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_cenarios_created ON cenarios(created_at DESC);
CREATE INDEX idx_simulacoes_cenario ON simulacoes(cenario_id);
```

## Variáveis de ambiente

- `DATABASE_URL`: connection string PostgreSQL (ex.: `postgresql://user:pass@localhost:5432/planejaia`).
