# Sistema bancário em FastAPI 
---
## Objetivo
- Fiz esse projeto com propósito de aprendizagem e consolidação habilidades que adquiri

> class AccountService
- Criar uma conta: `create_account()`

> class UserService 
- Criar um novo usuário `create_user()`
  
  
## Como rodar localmente
  - Crie um arquivo `.env`
   ```
    DATABASE_URL=<url-do-seu-db>
    SECRET_KEY=<chave-secreta>
   ```
  - Rode no teminal: `pip install -r requirements.txt`
  - Inicie a migração : `alembic init alembic`
  - Faça a migração: `alembic revision --autogenerate -m "First migration"`
  - Suba a migração: `alembic upgrade head`
  - Rode o FastAPI + Uvicorn : `uvicorn app.main:app 8000`
## Como rodar via docker-compose 
    - docker ... 
  