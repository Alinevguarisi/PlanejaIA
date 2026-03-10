# PlanejaIA — Sistema Inteligente de Planejamento Financeiro Pessoal

Fase 1: MVP técnico para portfólio. Backend em Python (FastAPI), motor financeiro implementado manualmente, persistência em PostgreSQL.

## Funcionalidades

- **Entrada**: salário mensal, lista de dívidas (valor, taxa, parcela mínima, prazo), gastos fixos, valor para investir, perfil de risco (conservador / moderado / arrojado).
- **Saída**:
  - Melhor estratégia para quitação das dívidas (Snowball vs Avalanche).
  - Simulação mês a mês da amortização.
  - Projeção de crescimento patrimonial (juros compostos) em 5, 10 e 20 anos.
  - Comparação entre cenários (conservador, moderado, arrojado) e Monte Carlo simplificado.
  - Explicação personalizada da estratégia recomendada.

## Requisitos

- Python 3.11+
- PostgreSQL 14+ (opcional para apenas simulações stateless)

## Instalação

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
cp .env.example .env     # Ajuste DATABASE_URL se usar PostgreSQL
```

## Como iniciar o backend

```bash
uvicorn app.main:app --reload
```

- **API:** http://localhost:8000  
- **Documentação (Swagger):** http://localhost:8000/docs  
- **Saúde:** http://localhost:8000/health  

Guia passo a passo: [COMO_INICIAR.md](COMO_INICIAR.md).  
Hospedagem (Render, Railway, etc.): [docs/HOSPEDAGEM.md](docs/HOSPEDAGEM.md).

## Interface web (dashboard)

O projeto inclui uma interface em React para visualizar o plano financeiro.

**Pré-requisito:** backend rodando em `http://127.0.0.1:8000`.

```bash
cd web
npm install
npm run dev
```

Acesse **http://localhost:3000**. Preencha os dados, clique em **Ver meu plano** e visualize cards, gráficos de dívida e projeção de patrimônio, além da explicação em texto.  
Cores e layout: [web/docs/DESIGN.md](web/docs/DESIGN.md).  

## Exemplo de payload (POST /api/v1/simulacao/completa)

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
    }
  ]
}
```

## Estrutura do projeto

- `app/` — aplicação FastAPI  
  - `api/routes/` — endpoints  
  - `services/` — orquestração  
  - `engine/` — motor financeiro (juros compostos, amortização, Snowball/Avalanche, Monte Carlo)  
  - `domain/` — regras de negócio e perfil de risco  
  - `models/` — schemas Pydantic e modelos SQLAlchemy  
  - `repository/` — acesso a dados  
- **`web/`** — interface React (Vite + Tailwind + Recharts)  
  - Formulário de simulação, dashboard com cards, gráficos e explicação do plano  
  - Ver [web/docs/DESIGN.md](web/docs/DESIGN.md) para paleta e layout  
- `docs/` — ARCHITECTURE.md, API.md, DATABASE.md  
- `tests/` — testes unitários e de API  

## Testes

```bash
pytest tests/ -v
```

## Documentação

- [Arquitetura e design](docs/ARCHITECTURE.md)  
- [Endpoints e payloads](docs/API.md)  
- [Modelagem e banco](docs/DATABASE.md)  

## Licença

Projeto de portfólio — uso educacional.
