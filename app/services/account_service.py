# app/services/account_service.py 
from sqlalchemy.orm import Session 
from app.models.account import Account 
import random 

class AccountService:

    @staticmethod 
    def create_account(db: Session, user_id: int):
        account = Account(
            user_id=user_id,
            account_number=_generate_account_number(),
            balance=0
        )

        db.add(account)
        db.commit()
        db.refresh(account)
        return account 
    
    def _generate_account_number():
        return str(random.randint(10000000, 99999999))

