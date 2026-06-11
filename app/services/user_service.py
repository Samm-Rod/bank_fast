# app/services/user_account.py 

from sqlalchemy.orm import Session
from app.models.user import User
from app.services.account_service import AccountService


class UserService: 
    def __init__(self):
        self.account_service = AccountService()
    
    def create_user(self, db: Session, data):
        user = User(
            name=data.name, 
            email=data.email,
            password_hash=data.password_hash
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        # Todo usuário nasce com uma conta
        self.account_service.create_account(db, user.id)
        return user 