# app/models/account.py 

from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class Account(Base):
    __tablename__ = "accounts"

    id: Mapped[int] = mapped_column(primary_key=True)
    account_number: Mapped[str] = mapped_column(String(20),unique=True)
    balance: Mapped[Decimal] = mapped_column(Numeric(15, 2),default=0)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user = relationship("User",back_populates="accounts")
    outgoing_transactions = relationship("Transaction",foreign_keys="Transaction.source_account_id",back_populates="source_account")
    incoming_transactions = relationship("Transaction",foreign_keys="Transaction.destination_account_id",back_populates="destination_account")