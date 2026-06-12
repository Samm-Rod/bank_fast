# app/services/transaction_service.py
from sqlalchemy.orm import Session 
from app.models.account import Account
from app.models.transactions import Transaction, TransactionType
from fastapi import HTTPException



class TransactionService:

    # Cria nova transação 
    @staticmethod
    def create_transaction(
            db: Session, 
            amount: float, 
            transaction_type: TransactionType, 
            source_account_id: int | None = None, 
            destination_account_id: int | None = None, 
            description: str | None = None
        ):

        transaction = Transaction(
            amount=amount, 
            transaction_type=transaction_type,
            source_account_id=source_account_id,
            destination_account_id=destination_account_id,
            description=description
        )

        db.add(transaction)
        return transaction 


    # Extrato da conta - Retorna todas as transações de entrada e saída
    @staticmethod
    def get_account_statement(
        db: Session, 
        account_id: int
    ):
        account = db.query(Account).filter(Account.id == account_id).first()
        if not account:
            raise HTTPException(status_code=404, detail="Account not found!")
        
        transactions = (
            db.query(Transaction)
            .filter(
                (Transaction.source_account_id == account_id) | 
                (Transaction.destination_account_id == account_id)
            )
            .order_by(Transaction.created_at.desc())
            .all()
        )

        return transactions