# app/schemas/account_schema.py 

from pydantic import BaseModel, Field
from decimal import Decimal
from app.models.account import AccountStatus


class AccountResponse(BaseModel):
    id: int
    user_id: int
    account_number: str
    balance: Decimal
    status: AccountStatus

    model_config = {"from_attributes": True}


class DepositRequest(BaseModel):
    account_number: str
    amount: Decimal = Field(gt=0)


class WithdrawRequest(BaseModel):
    account_number: str
    amount: Decimal = Field(gt=0)


class TransferRequest(BaseModel):
    account_number: str
    destination_account_number: str
    amount: Decimal = Field(gt=0)

class TransferResponse(BaseModel):
    source_account_number: str
    destination_account_number: str
    amount: Decimal
    source_balance: Decimal  # saldo após a transferência

    model_config = {"from_attributes": False}  # não vem direto do SQLAlchemy





