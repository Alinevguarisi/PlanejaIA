# Como iniciar o backend do PlanejaIA

## No seu computador (desenvolvimento)

### 1. Pré-requisitos

- **Python 3.11 ou superior** — [python.org](https://www.python.org/downloads/)
- (Opcional) **PostgreSQL** — só é necessário se você for usar a funcionalidade de salvar cenários. Para apenas rodar simulações, o backend funciona sem banco.

### 2. Abrir o projeto no terminal

No Windows (PowerShell ou CMD):

```powershell
cd C:\Users\Aline\Desktop\PlanejaIA
```

### 3. Criar e ativar o ambiente virtual

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Você deve ver algo como `(.venv)` no início da linha do terminal.

### 4. Instalar as dependências

```powershell
pip install -r requirements.txt
```

### 5. Configurar variáveis de ambiente (opcional)

Se for usar PostgreSQL (para salvar cenários):

```powershell
copy .env.example .env
```

Abra o arquivo `.env` e ajuste a linha `DATABASE_URL` com o endereço do seu banco (usuário, senha, host e nome do banco).

Se **não** for usar banco, pode pular esta etapa — as simulações funcionam normalmente.

### 6. Iniciar o servidor

**Opção A — Pelo terminal (PowerShell ou CMD):**

```powershell
uvicorn app.main:app --reload
```

**Opção B — Pelo script (sem abrir o terminal):**

Dê dois cliques no arquivo **`iniciar_servidor.bat`** na pasta do projeto. Ele ativa o ambiente virtual e sobe o servidor. Quando aparecer `Uvicorn running on http://127.0.0.1:8000`, abra o navegador em **http://127.0.0.1:8000/docs**.

- **`--reload`** — reinicia o servidor automaticamente quando você alterar o código (útil em desenvolvimento).

### 7. Acessar a aplicação

- **API (raiz):** [http://localhost:8000](http://localhost:8000) ou [http://127.0.0.1:8000](http://127.0.0.1:8000)
- **Documentação interativa (Swagger):** [http://localhost:8000/docs](http://localhost:8000/docs)
- **Verificação de saúde:** [http://localhost:8000/health](http://localhost:8000/health)

Para testar a simulação completa, use **POST** em `/api/v1/simulacao/completa` pela aba "Try it out" no Swagger ou por um cliente como Postman/Insomnia.

---

### Posso usar o "Go Live" do Cursor para abrir a API?

**Não.** O botão **Go Live** (ou "Live Server") serve apenas **arquivos estáticos** (HTML, CSS, JS de uma pasta). A API do PlanejaIA é um **servidor Python (FastAPI)** e precisa ser iniciada com **uvicorn** no terminal ou pelo **`iniciar_servidor.bat`**. São coisas diferentes: Go Live = front estático; uvicorn = backend da API.

---

### Se ainda der erro ao rodar `uvicorn`

1. Confirme que está na pasta do projeto:
   ```powershell
   cd C:\Users\Aline\Desktop\PlanejaIA
   ```
2. Confirme que o ambiente virtual está ativo (deve aparecer `(.venv)` no início da linha).
3. Se aparecer erro de import (ex.: `cannot import name 'get_retorno_esperado_anual'`), feche o terminal, abra de novo, ative o `.venv` e rode de novo — às vezes o Python usa cache antigo.
4. Ou use o **`iniciar_servidor.bat`**: dois cliques no arquivo na pasta do projeto (ele já entra na pasta certa e ativa o venv).

---

## Resumo rápido (já com o ambiente configurado)

```powershell
cd C:\Users\Aline\Desktop\PlanejaIA
.venv\Scripts\activate
uvicorn app.main:app --reload
```

Depois acesse: **http://localhost:8000/docs**
