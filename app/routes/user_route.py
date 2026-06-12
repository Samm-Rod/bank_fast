# app/router/user_router.py 

from sqlalchemy import select 
from sqlalchemy.orm import Session 
from fastapi import APIRouter, Depends, HTTPException

from app.db.database import get_db
from app.models.user import User
from app.services.user_service import UserService
from app.schemas.user_schema import UserCreate, UserResponse


router = APIRouter(prefix="/user", tags=["User"])


@router.post("/create", response_model=UserResponse, status_code=201)
async def create_user(data: UserCreate, db: Session = Depends(get_db)):
    try:
        return UserService.create_user(db, data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    


