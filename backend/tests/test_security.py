from app.security import hash_password, verify_password


def test_hash_password():
    password = "SecureBankTest2027!"
    hashed = hash_password(password)

    assert hashed != password
    assert hashed.startswith("$argon2id$")


def test_password_salt():
    password = "SecureBankTest2027!"

    first_hash = hash_password(password)
    second_hash = hash_password(password)

    assert first_hash != second_hash


def test_verify_password():
    password = "SecureBankTest2027!"
    hashed = hash_password(password)

    assert verify_password(password, hashed)
    assert not verify_password("wrong-password", hashed)