# app/models/transactions.py 

import enum
from decimal import Decimal
from datetime import datetime, timezone

from sqlalchemy import (DateTime,Enum,ForeignKey,Numeric,String)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class TransactionType(str, enum.Enum):
    DEPOSIT = "deposit"
    WITHDRAW = "withdraw"
    TRANSFER = "transfer"


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True)
    amount: Mapped[Decimal] = mapped_column(Numeric(15, 2))
    transaction_type: Mapped[TransactionType] = mapped_column(Enum(TransactionType))
    description: Mapped[str | None] = mapped_column(String(255),nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))
    source_account_id: Mapped[int | None] = mapped_column(ForeignKey("accounts.id"),nullable=True)
    destination_account_id: Mapped[int | None] = mapped_column(ForeignKey("accounts.id"),nullable=True)
    source_account = relationship("Account",foreign_keys=[source_account_id],back_populates="outgoing_transactions")
    destination_account = relationship("Account",foreign_keys=[destination_account_id],back_populates="incoming_transactions")