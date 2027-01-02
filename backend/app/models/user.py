from datetime import date

from sqlalchemy import String, Date
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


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