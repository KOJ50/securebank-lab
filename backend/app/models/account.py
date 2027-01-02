from sqlalchemy import (
    BigInteger,
    String,
    ForeignKey,
    CheckConstraint,
    text
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.transfer import Transfer

class Account(Base):
    __tablename__ = "accounts"

    __table_args__ = (
        CheckConstraint("balance >= 0"),
    )

    account_id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True # 자동 증가
    )

    account_number: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        unique=True # 고유값
    )

    user_id: Mapped[str] = mapped_column(
        String(30),
        ForeignKey("users.user_id"),
        nullable=False
    )

    balance: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        server_default=text("0")
    )

    account_pin_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # ORM 관계 지정: 계좌 소유자 객체 조회 가능 - 계좌 소유자, 해당 계좌 입출금 내역 조회
    user: Mapped["User"] = relationship(
        back_populates="accounts"
    )

    sent_transfers: Mapped[list["Transfer"]] = relationship(
        back_populates="sender_account",
        foreign_keys="Transfer.sender_account_id"
    )

    received_transfers: Mapped[list["Transfer"]] = relationship(
        back_populates="receiver_account",
        foreign_keys="Transfer.receiver_account_id"
    )