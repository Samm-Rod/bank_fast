# app/models/account.py 

from decimal import Decimal
from sqlalchemy import DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from enum import Enum as PyEnum
from sqlalchemy import Enum as SQLAlchemyEnum
from app.db.database import Base
from datetime import datetime, timezone


class AccountStatus(str, PyEnum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    BLOCKED = "blocked"



class Account(Base):
    __tablename__ = "accounts"

    id: Mapped[int] = mapped_column(primary_key=True)
    account_number: Mapped[str] = mapped_column(String(20),unique=True)
    balance: Mapped[Decimal] = mapped_column(Numeric(15, 2),default=0)
    status: Mapped[AccountStatus] = mapped_column(SQLAlchemyEnum(AccountStatus), default=AccountStatus.ACTIVE, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user = relationship("User",back_populates="accounts")
    outgoing_transactions = relationship("Transaction",foreign_keys="Transaction.source_account_id",back_populates="source_account")
    incoming_transactions = relationship("Transaction",foreign_keys="Transaction.destination_account_id",back_populates="destination_account")