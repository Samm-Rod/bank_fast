# app/services/account_service.py 
from fastapi import HTTPException

from sqlalchemy.orm import Session 
from app.models.account import Account, AccountStatus
from app.models.user import User
from app.models.transactions import TransactionType
from app.services.transaction_service import TransactionService
import random 

class AccountService:

    # Create a new account 
    @staticmethod 
    def create_account(db: Session, user_id: int):
        account = Account(
            user_id=user_id,
            account_number=AccountService._generate_account_number(),
            balance=0, 
            status=AccountStatus.ACTIVE
        )

        db.add(account)
        db.commit()
        db.refresh(account)
        return account 
    
    @staticmethod
    def _generate_account_number():
        return str(random.randint(10000000, 99999999))
    

    # Busca dados do usuário 
    @staticmethod
    def get_my_data(db: Session, user_id: int):
        account = db.query(Account).filter(Account.user_id == user_id).first()
        if not account:
            raise HTTPException(status_code=404, detail="User not found!")
        return account 

    # Usará quando tiver o JWT, trocar por user_id
    # @staticmethod
    # def get_my_data(db: Session, current_user: User):
    #     return current_user  # já vem do token, só retorna
    

    # Deposit in account 
    @staticmethod
    def deposit_money(db: Session, account_number: str, amount: float):
        account = db.query(Account).filter(Account.account_number == account_number).first()

        if not account:
            raise HTTPException(status_code=404, detail="Account not found!")
        if account.status != AccountStatus.ACTIVE:
            raise HTTPException(status_code=404, detail="Inactive or blocked account")
        
        TransactionService.create_transaction(
            db=db,
            amount=amount,
            transaction_type=TransactionType.DEPOSIT,
            destination_account_id=account.id,
            description="Depósito"
        )

        account.balance += amount 
        db.commit()
        db.refresh(account)
        return account 
    
    # WithDraw in account 
    @staticmethod
    def withdraw_money(db: Session, account_number: str, amount: float):
        account = db.query(Account).filter(Account.account_number == account_number).first()
        
        if not account:
            raise HTTPException(status_code=404, detail="Account not found!")
        if account.status != AccountStatus.ACTIVE:
            raise HTTPException(status_code=404, detail="Inactive or blocked account")
        if account.balance < amount: 
            raise HTTPException(status_code=400, detail="There is no money in your account.")
        

        TransactionService.create_transaction(
            db=db,
            amount=amount,
            transaction_type=TransactionType.WITHDRAW,
            destination_account_id=account.id,
            description="Saque"
        )
        
        account.balance -= amount
        db.commit()
        db.refresh(account)
        return account 


    # Transfer money to account
    @staticmethod
    def transfer_money(db: Session, account_number: str, dest_number: str, amount: float):
        account = db.query(Account).filter(Account.account_number == account_number).first()
        
        # Account 
        if not account:
            raise HTTPException(status_code=404, detail="Account not found!")
        if amount <= 0:
            raise HTTPException(status_code=400, detail="Amount must be greater than zero.")
        if account.status != AccountStatus.ACTIVE:
            raise HTTPException(status_code=404, detail="Inactive or blocked account")
        if account.balance <= amount: 
            raise HTTPException(status_code=400, detail="There is no money in your account.")
        if account.account_number == dest_number:
            raise HTTPException(status_code=400, detail="Identical accounts cannot be used for transactions between them.")
        

        # Target account
        dest_account = db.query(Account).filter(Account.account_number == dest_number).first()
        if not dest_account:
            raise HTTPException(status_code=404, detail="Destination account not found!")
        if dest_account.status != AccountStatus.ACTIVE:
            raise HTTPException(status_code=400, detail="Destination account is inactive or blocked.")


        TransactionService.create_transaction(
            db=db,
            amount=amount,
            transaction_type=TransactionType.TRANSFER,
            source_account_id=account.id,
            destination_account_id=account.id,
            description="Transferência"
        )


        # Atomic transfer
        account.balance -= amount
        dest_account.balance += amount 

        db.commit()
        db.refresh(account)
        db.refresh(dest_account)


        return {
            "source_account_number": account.account_number,
            "destination_account_number": dest_account.account_number,
            "amount": amount,
            "source_balance": account.balance
        }




















