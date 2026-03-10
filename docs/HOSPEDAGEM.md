# Onde hospedar o backend do PlanejaIA

Sim, é possível hospedar o backend em vários serviços. Abaixo estão opções que suportam **Python (FastAPI)** e, quando você quiser, **PostgreSQL**.

---

## Opções gratuitas ou com camada grátis

### 1. **Render** (recomendado para começar)

- **Site:** [render.com](https://render.com)
- **Backend:** cria um **Web Service** conectando ao seu repositório Git (GitHub/GitLab). Escolha **Docker** ou **Python** e comando de start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- **Banco:** oferece **PostgreSQL** gratuito (com limite de uso). Você configura a variável `DATABASE_URL` no painel do serviço.
- **Idioma:** painel em inglês; sua API e respostas podem ficar 100% em português.

**Passos resumidos:**  
1) Subir o projeto no GitHub.  
2) Em Render → New → Web Service → conectar o repositório.  
3) Definir comando: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.  
4) (Opcional) Criar um PostgreSQL e colar a URL em `DATABASE_URL`.

---

### 2. **Railway**

- **Site:** [railway.app](https://railway.app)
- **Backend:** deploy por GitHub ou CLI. Railway detecta Python e pode usar um `Procfile` com: `web: uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- **Banco:** PostgreSQL disponível no mesmo painel; você adiciona a variável `DATABASE_URL` ao projeto.

---

### 3. **Fly.io**

- **Site:** [fly.io](https://fly.io)
- **Backend:** você cria um `Dockerfile` (ou usa um já pronto para FastAPI) e faz o deploy com a CLI `fly launch` / `fly deploy`.
- **Banco:** pode usar o PostgreSQL gerenciado do Fly ou um serviço externo e configurar `DATABASE_URL`.

---

### 4. **PythonAnywhere**

- **Site:** [pythonanywhere.com](https://www.pythonanywhere.com)
- **Backend:** você sobe o projeto e configura um app WSGI apontando para a aplicação FastAPI (via adaptador como `asgi-adapter` ou servindo com uvicorn em um script).
- **Banco:** MySQL incluso no plano gratuito; para PostgreSQL é preciso usar um serviço externo (ex.: Render, Neon) e configurar `DATABASE_URL`.

---

### 5. **Neon** (só banco) + qualquer host de backend

- **Site:** [neon.tech](https://neon.tech)
- **Uso:** PostgreSQL gratuito na nuvem. Você usa o **Neon** apenas como banco e hospeda o backend em **Render**, **Railway**, **Fly.io**, etc., configurando `DATABASE_URL` com a URL fornecida pelo Neon.

---

## O que você precisa em qualquer hospedagem

1. **Porta dinâmica:** o servidor deve escutar na porta que o provedor define (geralmente via variável `PORT`), por exemplo:  
   `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
2. **Variável `DATABASE_URL`:** se for usar PostgreSQL, configure com a URL do banco (usuário, senha, host, nome do banco).
3. **Repositório Git:** a maioria dos serviços conecta ao GitHub/GitLab e faz deploy automático a cada push.

---

## Deixar a aplicação toda em português

O backend já está configurado para:

- Respostas da API em português (ex.: mensagens de validação, explicação da estratégia).
- Endpoint de saúde retornando `{"estado": "ok"}`.
- Documentação da API (Swagger) com títulos e descrições em português.

Assim, tanto no seu computador quanto em qualquer hospedagem, a aplicação permanece toda em português para quem consome a API.
