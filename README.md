# 🏦 Bank FastAPI

Sistema bancário desenvolvido com **FastAPI** e **PostgreSQL**, criado com objetivo de aprendizagem e consolidação de habilidades em desenvolvimento backend.

---

## 🚀 Funcionalidades

- Cadastro e autenticação de usuários com JWT
- Criação automática de conta bancária ao cadastrar usuário
- Depósito, saque e transferência entre contas
- Registro de todas as transações com histórico completo
- Validações de negócio: saldo insuficiente, conta inativa, transferência para mesma conta
- Transações atômicas — se algo falhar, nenhuma operação é salva

---

## 🛠️ Tecnologias

- **FastAPI** — framework web
- **PostgreSQL** — banco de dados
- **SQLAlchemy** — ORM
- **Alembic** — migrations
- **Pydantic v2** — validação de dados
- **Passlib + bcrypt** — hash de senhas
- **Docker** — containerização

---

## ⚙️ Como rodar localmente

**1. Clone o repositório**
```bash
git clone https://github.com/seu-usuario/bank-fastapi.git
cd bank-fastapi
```

**2. Crie o ambiente virtual e instale as dependências**
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**3. Configure as variáveis de ambiente**

Crie um arquivo `.env.local` na raiz do projeto:


**4. Crie o banco de dados**
```bash
sudo -u postgres psql -c "CREATE DATABASE bank_fast_db;"
```

**5. Rode as migrations**
```bash
alembic upgrade head
```

**6. Inicie o servidor**
```bash
uvicorn main:app --reload
```

Acesse a documentação interativa em: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🐳 Como rodar via Docker

```bash
docker-compose up --build
```

## Para interromer e remover o docker compose 
```bash 
  docker compose down
  docker rmi bank_fast-bank_fast:latest postgres:17
```

---

## 📌 Endpoints

### Usuários
| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/user/create` | Cadastrar novo usuário |

### Contas
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/account/{user_id}` | Buscar conta do usuário |
| POST | `/account/deposit` | Realizar depósito |
| POST | `/account/withdraw` | Realizar saque |
| POST | `/account/transfer` | Realizar transferência |

### Transações
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/transactions/account/{account_id}` | Extrato da conta |

---

## 🗂️ Estrutura do projeto
```
bank_fast/

├── app/

│   ├── db/

│   ├── models/

│   ├── routes/

│   ├── schemas/

│   └── services/

├── alembic/

├── main.py

├── requirements.txt

└── .env.local
```
---

## 📝 Observações

- O arquivo `.env.local` não é versionado — crie manualmente seguindo o exemplo acima
- Ao cadastrar um usuário, uma conta bancária é criada automaticamente
- Todas as senhas são armazenadas com hash bcrypt, nunca em texto puro