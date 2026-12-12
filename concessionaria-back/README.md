# Concessionária — Backend (Flask + PostgreSQL)

API JSON com Flask, Flask-SQLAlchemy e Flask-Login. Roda na porta **5000**.
O frontend (React) fica em outro projeto: `concessionaria-front`.

## Arquitetura
```
app/
├── controllers/   # rotas da API (Blueprints) — só recebem/devolvem JSON
├── services/      # regras de negócio e validações
├── repositories/  # acesso ao banco (Flask-SQLAlchemy)
├── models/        # tabelas
└── utils/         # validators e exceptions
```
Fluxo: `controller → service → repository → PostgreSQL`.

## Autenticação (Flask-Login)
- `POST /api/auth/login` confere a senha e chama `login_user(...)`, gravando o login num cookie de sessão (httponly).
- Rotas protegidas usam `@login_required`; sem login respondem **401** em JSON.
- CORS liberado (com credenciais) só para o React em `localhost:5173` / `127.0.0.1:5173`.
  Para outra origem, defina `CORS_ORIGINS` no `.env` (separe por vírgula).

## Como rodar
```bash
python -m venv .venv
.venv\Scripts\activate            # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env            # Linux/Mac: cp .env.example .env  (ajuste DATABASE_URL e SECRET_KEY)
# no PostgreSQL:  CREATE DATABASE concessionaria;
flask --app run criar-funcionario admin 123456
python run.py
```
As tabelas são criadas automaticamente na inicialização.

## Rotas
Todas começam com `/api` e exigem login, exceto `POST /api/auth/login`.

| Método | Rota | Descrição |
|---|---|---|
| POST | /api/auth/login | `{login, senha}` |
| POST | /api/auth/logout | encerra a sessão |
| GET | /api/auth/me | funcionário logado |
| POST | /api/clientes | `{nome, email, telefone}` |
| GET | /api/clientes, /api/clientes/<id> | listar / buscar |
| PUT | /api/clientes/<id> | atualizar |
| DELETE | /api/clientes/<id> | remover |
| POST | /api/veiculos | `{marca, modelo, ano, placa, preco}` |
| GET | /api/veiculos | todos |
| GET | /api/veiculos/disponiveis?marca=&modelo= | busca entre disponíveis |
| PATCH | /api/veiculos/<placa> | `{preco}` e/ou `{disponivel}` |
| DELETE | /api/veiculos/<placa> | remover |
| POST | /api/vendas | `{placa, cliente_id, forma_pagamento, valor_venda?, data_venda?}` |
| GET | /api/vendas | histórico |

Formas de pagamento: dinheiro, pix, cartao_credito, cartao_debito, financiamento, boleto.
