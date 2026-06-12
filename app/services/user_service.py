# app/services/user_account.py 
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.user import User
from app.services.account_service import AccountService
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserService: 
    
    @staticmethod
    def create_user(db: Session, data):
        existing = db.query(User).filter(User.email == data.email).first()
        if existing:
            raise ValueError("Email já cadastrado!")
        
        user = User(
            name=data.name, 
            email=data.email,
            password_hash=pwd_context.hash(data.password)
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        # Todo usuário nasce com uma conta
        AccountService.create_account(db, user.id)
        return user 
    


