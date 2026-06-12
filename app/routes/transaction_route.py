# app/routes/transaction_route.py 
from sqlalchemy.orm import Session 
from fastapi import APIRouter, Depends, HTTPException

from app.db.database import get_db
from app.services.transaction_service import TransactionService
from app.schemas.transaction_schema import TransactionResponse


router = APIRouter(prefix="/transactions", tags=["transactions"])

# Pega todos os eventos de transações da conta 
@router.get("/account/{account_id}", response_model=list[TransactionResponse])
async def all_transactions(account_id: int , db: Session = Depends(get_db)):
    try: 
        return TransactionService.get_account_statement(db, account_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=f"Transaction not found {e}")
    
