from datetime import datetime

from sqlalchemy import (
    BigInteger,
    DateTime,
    ForeignKey,
    CheckConstraint,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Transfer(Base):
    __tablename__ = "transfers"

    __table_args__ = (
        CheckConstraint("amount > 0"),
        CheckConstraint(
            "sender_account_id <> receiver_account_id"
        ),
    )

    transfer_id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    transfer_date: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp()
    )

    sender_account_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("accounts.account_id"),
        nullable=False
    )

    receiver_account_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("accounts.account_id"),
        nullable=False
    )

    amount: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False
    )