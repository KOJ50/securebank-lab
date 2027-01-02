from datetime import date

from sqlalchemy import String, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.account import Account

class User(Base):
    # 테이블 지정
    __tablename__ = "users"

    # ORM 자료형 표기
    user_id: Mapped[str] = mapped_column(
        String(30),
        primary_key=True # 기본키 지정
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    username: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    birth: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    # ORM 관계 지정: 사용자 보유 계좌 객체 조회 가능
    accounts: Mapped[list["Account"]] = relationship(
        back_populates="user"
    )