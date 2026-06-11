# app/schemas/transaction_schema.py
from pydantic import BaseModel, EmailStr
from datetime import datetime 
from decimal import Decimal 
from pydantic import BaseModel
from app.models.transactions import TransactionType


# O que chega na criação - cliente não manda id, created_at, nem os account_ids
class TransactionCreate(BaseModel):
    amount: Decimal 
    transaction_type: TransactionType
    description: str | None = None

# O que a API devolve - Resposta completa
class TransactionResponse(BaseModel):
    id: int 
    amount: Decimal 
    transaction_type: TransactionType 
    decription: str | None = None 
    created_at: datetime 
    source_account_id: int | None = None 
    destination_account_id: int | None = None 

    model_config = {"from_attributes": True}

