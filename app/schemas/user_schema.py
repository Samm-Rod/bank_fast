
# app/schemas/user_schema.py
from pydantic import BaseModel, EmailStr
from app.schemas.account_schema import AccountResponse

# Criação de usuário - o que o cliente manda
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str 


# Resposta - O que a API devolve 
class UserResponse(BaseModel):
    id: int 
    name: str 
    email: EmailStr 
    accounts: list["AccountResponse"] = []

    model_config = {"from_attributes": True} # Permite converter do SQLAlchemy direto 


# Login
class UserLogin(BaseModel):
    email: EmailStr
    password: str 


# Token JWT retornado no login
class Token(BaseModel):
    access_token: str 
    token_type: str = "bearer"

    
