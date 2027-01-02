from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models import User
from app.schemas.auth import UserRegister
from app.security import hash_password


class DuplicateUserError(Exception):
    pass


def register_user(
    db: Session,
    data: UserRegister
) -> User:

    # 사용자 ID 중복 확인
    # db.get() 메서드를 사용하여 기본키를 기준으로 기존 사용자 조회
    existing_user = db.get(User, data.user_id)

    if existing_user is not None:
        raise DuplicateUserError()

    # 사용자 ORM 객체 생성
    # User() 새로운 사용자 ORM 객체 생성
    user = User(
        user_id=data.user_id,
        password_hash=hash_password(
            data.password.get_secret_value()
        ),
        username=data.username,
        birth=data.birth
    )

    # db.commit() 메서드를 사용하여 트랜잭션 확정
    # db.rollback() 메서드를 사용하여 실패한 트랜잭션 취소
    try:
        db.add(user)
        db.commit()

    except IntegrityError as error:
        db.rollback()

        original_error = error.orig

        # MySQL 중복 키 오류
        if (
            original_error is not None
            and original_error.args
            and original_error.args[0] == 1062
        ):
            raise DuplicateUserError() from error

        raise
    return user