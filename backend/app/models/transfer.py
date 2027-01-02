from datetime import datetime

from sqlalchemy import (
    BigInteger,
    DateTime,
    ForeignKey,
    CheckConstraint,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.account import Account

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

    # ORM 관계 지정: 송금 계좌, 수신 계좌 객체 조회 가능
    sender_account: Mapped["Account"] = relationship(
        back_populates="sent_transfers",
        foreign_keys=[sender_account_id]
    )

    receiver_account: Mapped["Account"] = relationship(
        back_populates="received_transfers",
        foreign_keys=[receiver_account_id]
    )