from sqlalchemy import select

from app.database import SessionLocal
from app.models import User, Account, Transfer


# 1. 사용자 조회
def test_user_model():
    with SessionLocal() as db:
        user = db.get(User, "user01")

        assert user is not None
        assert user.user_id == "user01"


# 2. 계좌 조회
def test_account_model():
    with SessionLocal() as db:
        account = db.scalars(
            select(Account).where(
                Account.account_number == "100000000001"
            )
        ).one()

        assert account.user_id == "user01"
        assert account.balance >= 0


# 3. 송금 조회
def test_transfer_model():
    with SessionLocal() as db:
        transfer = db.scalars(
            select(Transfer)
        ).first()

        assert transfer is not None
        assert transfer.amount > 0

        assert (
            transfer.sender_account_id
            != transfer.receiver_account_id
        )


# 4. 사용자와 계좌 관계
def test_user_account_relationship():
    with SessionLocal() as db:
        user = db.get(User, "user01")

        assert user is not None
        assert len(user.accounts) > 0

        for account in user.accounts:
            assert account.user is user


# 5. 계좌와 송금 관계
def test_account_transfer_relationship():
    with SessionLocal() as db:
        transfer = db.scalars(
            select(Transfer)
        ).first()

        assert transfer is not None

        sender = transfer.sender_account
        receiver = transfer.receiver_account

        assert sender.account_id == transfer.sender_account_id
        assert receiver.account_id == transfer.receiver_account_id

        assert transfer in sender.sent_transfers
        assert transfer in receiver.received_transfers