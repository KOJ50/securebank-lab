from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.database import SessionLocal
from app.models import User
from app.security import verify_password


client = TestClient(app)


@pytest.fixture
def user_data():
    # 테스트마다 고유한 사용자 ID 생성
    data = {
        "user_id": "reg_" + uuid4().hex[:24],
        "password": "SecureBankTest2027!",
        "username": "registerTest",
        "birth": "2000-01-01"
    }

    with SessionLocal() as db:
        assert db.get(User, data["user_id"]) is None

    yield data

    # 테스트 종료 후 생성한 사용자만 제거
    with SessionLocal() as db:
        user = db.get(User, data["user_id"])

        if user is not None:
            db.delete(user)
            db.commit()


def test_register(user_data):
    response = client.post(
        "/api/auth/register",
        json=user_data
    )

    assert response.status_code == 201

    result = response.json()

    assert result["user_id"] == user_data["user_id"]
    assert "password" not in result
    assert "password_hash" not in result

    with SessionLocal() as db:
        user = db.get(User, user_data["user_id"])

        assert user is not None
        assert user.password_hash != user_data["password"]

        assert verify_password(
            user_data["password"],
            user.password_hash
        )


def test_duplicate_register(user_data):
    first = client.post(
        "/api/auth/register",
        json=user_data
    )

    assert first.status_code == 201

    response = client.post(
        "/api/auth/register",
        json=user_data
    )

    assert response.status_code == 409


@pytest.mark.parametrize(
    "invalid_data",
    [
        {"user_id": ""},
        {"user_id": "a" * 31},
        {"password": "short"},
        {"username": ""},
        {"birth": "2999-01-01"}
    ]
)
def test_invalid_register(user_data, invalid_data):
    user_data.update(invalid_data)

    response = client.post(
        "/api/auth/register",
        json=user_data
    )

    assert response.status_code == 422
    assert user_data["password"] not in response.text