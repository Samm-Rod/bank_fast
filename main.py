# main.py

from fastapi import FastAPI

from app.routes.user_route import router as user_routes
from app.routes.account_route import router as account_routes 
from app.routes.transaction_route import router as transaction_routes 


app = FastAPI()
app.include_router(user_routes)
app.include_router(account_routes)
app.include_router(transaction_routes)


# uvicorn main:app --reload 