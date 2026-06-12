# app/routes/account_router.py 

from sqlalchemy import select 
from sqlalchemy.orm import Session 
from fastapi import APIRouter, Depends, HTTPException

from app.db.database import get_db
from app.services.account_service import AccountService
from app.schemas.account_schema import AccountResponse, DepositRequest, WithdrawRequest, TransferRequest, TransferResponse

router = APIRouter(prefix="/account", tags=["Account"])


@router.get("/{user_id}", response_model=AccountResponse)
def get_account(user_id: int, db: Session = Depends(get_db)):
    account = AccountService.get_my_data(db, user_id)
    return account

@router.post("/deposit", response_model=AccountResponse, status_code=200)
async def deposit_in_account(data: DepositRequest, db: Session = Depends(get_db)):
    try:
        return AccountService.deposit_money(db, data.account_number, data.amount)
    except ValueError as e: 
        raise HTTPException(status_code=400, detail=str(e))
    


@router.post("/withdraw", response_model=AccountResponse, status_code=200)
async def withdraw_in_account(data: WithdrawRequest, db: Session = Depends(get_db)):
    try:
        return AccountService.withdraw_money(db, data.account_number, data.amount)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    



@router.post("/transfer", response_model=TransferResponse, status_code=200)
async def transaction_in_account(data: TransferRequest, db: Session = Depends(get_db)):
    try: 
        return AccountService.transfer_money(db, data.account_number, data.destination_account_number, data.amount)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    







































