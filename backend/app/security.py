from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError

# PasswordHasher는 기본적으로 Argon2id 알고리즘을 사용하여 비밀번호를 해싱하고 검증하는 기능 제공
password_hasher = PasswordHasher()


# 비밀번호 해싱
def hash_password(password: str) -> str:
    return password_hasher.hash(password)


# 비밀번호 일치 여부 확인
def verify_password(
    password: str,
    password_hash: str
) -> bool:
    try:
        return password_hasher.verify(
            password_hash,
            password
        )

    except (VerificationError, InvalidHashError):
        return False