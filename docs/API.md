# API REST — Endpoints e payloads

## Base URL

`/api/v1` (prefixo opcional)

---

## POST /simulacao/completa

Simula cenário completo: estratégia de dívidas (Snowball vs Avalanche), amortização mês a mês, projeção patrimonial 5/10/20 anos e explicação.

### Request (JSON)

```json
{
  "salario_mensal": 8000.00,
  "gastos_fixos_mensais": 3500.00,
  "valor_investir": 500.00,
  "perfil_risco": "moderado",
  "dividas": [
    {
      "nome": "Cartão de crédito",
      "valor_total": 15000.00,
      "taxa_juros_anual": 0.1899,
      "parcela_minima": 450.00,
      "prazo_meses": 48
    },
    {
      "nome": "Empréstimo pessoal",
      "valor_total": 10000.00,
      "taxa_juros_anual": 0.0299,
      "parcela_minima": 350.00,
      "prazo_meses": 36
    }
  ]
}
```

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| salario_mensal | number | sim | Salário líquido mensal |
| gastos_fixos_mensais | number | sim | Gastos fixos (aluguel, contas, etc.) |
| valor_investir | number | sim | Valor disponível para investir após despesas/dívidas |
| perfil_risco | string | sim | `conservador`, `moderado` ou `arrojado` |
| dividas | array | sim | Lista de dívidas (pode ser vazia) |
| dividas[].nome | string | sim | Nome/identificação da dívida |
| dividas[].valor_total | number | sim | Saldo devedor total |
| dividas[].taxa_juros_anual | number | sim | Taxa anual (ex.: 0.1899 = 18,99%) |
| dividas[].parcela_minima | number | sim | Parcela mínima mensal |
| dividas[].prazo_meses | integer | sim | Prazo em meses |

### Response 200 (exemplo resumido)

```json
{
  "estrategia_dividas": {
    "recomendada": "avalanche",
    "snowball": {
      "total_juros": 4520.30,
      "meses_ate_quitar": 42,
      "cronograma_resumo": []
    },
    "avalanche": {
      "total_juros": 3980.15,
      "meses_ate_quitar": 40,
      "cronograma_resumo": []
    }
  },
  "amortizacao_detalhada": {
    "meses": [],
    "estrategia_utilizada": "avalanche"
  },
  "projecao_patrimonial": {
    "cenario_conservador": { "ano_5": 38000, "ano_10": 92000, "ano_20": 280000 },
    "cenario_moderado": { "ano_5": 42000, "ano_10": 115000, "ano_20": 420000 },
    "cenario_arrojado": { "ano_5": 45000, "ano_10": 135000, "ano_20": 580000 },
    "monte_carlo_percentis": { "p5": {}, "p50": {}, "p95": {} }
  },
  "explicacao": "Recomendamos a estratégia Avalanche pois..."
}
```

---

## POST /simulacao/dividas

Apenas comparação Snowball vs Avalanche e cronograma de amortização (sem projeção de investimento).

### Request

Mesmo body de `POST /simulacao/completa`, podendo omitir `valor_investir` e `perfil_risco` se não forem usados.

### Response 200

```json
{
  "recomendada": "avalanche",
  "snowball": { "total_juros": 4520.30, "meses_ate_quitar": 42, "cronograma": [] },
  "avalanche": { "total_juros": 3980.15, "meses_ate_quitar": 40, "cronograma": [] }
}
```

---

## POST /cenarios

Salva um cenário (payload de entrada) para reutilização.

### Request

```json
{
  "nome": "Meu cenário jan/2025",
  "payload": { ... }
}
```

`payload` = mesmo objeto do `POST /simulacao/completa`.

### Response 201

```json
{
  "id": "uuid-do-cenario",
  "nome": "Meu cenário jan/2025",
  "created_at": "2025-02-23T12:00:00Z"
}
```

---

## GET /cenarios/{id}

Retorna um cenário salvo por ID.

### Response 200

```json
{
  "id": "uuid",
  "nome": "Meu cenário jan/2025",
  "payload": { ... },
  "created_at": "2025-02-23T12:00:00Z"
}
```

### Response 404

Cenário não encontrado.

---

## GET /cenarios

Lista cenários (com paginação opcional).

### Query

- `limit` (default 20), `offset` (default 0)

### Response 200

```json
{
  "items": [],
  "total": 10
}
```
