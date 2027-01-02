from sqlalchemy import (
    BigInteger,
    String,
    ForeignKey,
    CheckConstraint,
    text
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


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