from datetime import date
from typing import Annotated

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    SecretStr,
    StringConstraints,
    field_validator
)


# 회원가입 요청
class UserRegister(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # 회원가입 요청 시 필요한 필드 정의
    # Field() => 필드별 입력 제약조건 설정
    user_id: str = Field(
        min_length=3,
        max_length=30,
        pattern=r"^[a-zA-Z0-9_]+$"
    )

    password: SecretStr = Field(
        min_length=10,
        max_length=128
    )

    username: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
            max_length=30
        )
    ]

    birth: date

    @field_validator("birth")
    @classmethod
    def validate_birth(cls, value: date) -> date:
        if value > date.today():
            raise ValueError("Birth date cannot be in the future")

        return value


# 회원가입 응답
class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: str
    username: str
    birth: date