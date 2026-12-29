-- 초기 개발 및 테스트 전용 데이터
-- 실제 서비스에서는 이 파일을 실행하지 않는다.
-- 초기화 시 MYSQL_DATABASE로 선택된 데이터베이스에서 01-schema.sql 이후 실행한다.
-- 계좌 및 송금 ID는 AUTO_INCREMENT에 맡긴다.
-- 로그인 비밀번호 (테스트 전용): user01=TestUser01!, user02=TestUser02!, user03=TestUser03!
-- 계좌 PIN (테스트 전용): 100000000001=135790, 100000000002=246802, 100000000003=864209, 100000000004=975310
-- 비밀번호 및 PIN은 개별 salt를 적용한 실제 Argon2id 해시로 저장한다.

SET NAMES utf8mb4;

START TRANSACTION;

-- 1. 사용자 생성
INSERT INTO users (user_id, password_hash, username, birth)
VALUES
    ('user01', '$argon2id$v=19$m=65536,t=2,p=1$mYK2MBTcEV8ingpBl232mw$b1i0vZ/Me9feFafhqboM1ryGgd4X1Dz7gkZKrUZIR2c', 'test01', '2000-01-01'),
    ('user02', '$argon2id$v=19$m=65536,t=2,p=1$e1VS183+ZSlIabSiGnxgwA$zDHqGilu4k/I8aDwJy+uDUg5ZI2DhX0/2E/6wc4OWLI', 'test02', '2001-02-02'),
    ('user03', '$argon2id$v=19$m=65536,t=2,p=1$B8fMy0DDZGWDz03s5K1WYQ$L6Ppn17wU0U6p5+25uIxsro2toCxdiRQGrDVrNxaZ3Y', 'test03', '2002-03-03');

-- 2. 계좌 생성
-- 잔액은 아래 송금 내역 3건이 완료된 이후 시점의 값이다.
-- 송금 전 잔액: 1,150,000 / 370,000 / 280,000 / 0원
-- 송금 후 잔액: 1,000,000 / 500,000 / 300,000 / 0원
INSERT INTO accounts (account_number, user_id, balance, account_pin_hash)
VALUES
    ('100000000001', 'user01', 1000000, '$argon2id$v=19$m=65536,t=2,p=1$SKAZW07+3aYhW1/FxXaLwQ$yqm+bhw8MjCwvI9RK+9bIl/PXF2e3f59lwcO60rlrHw'),
    ('100000000002', 'user01', 500000, '$argon2id$v=19$m=65536,t=2,p=1$nzZROuZEZ7be0LHxBqVvKA$vrdZkE/S6zM8BbjlnuG8E6+2g8p21/7Vfnq7jv9YqtY'),
    ('100000000003', 'user02', 300000, '$argon2id$v=19$m=65536,t=2,p=1$wQPAJaXEFnlPg727n4CFtA$yosNrEzjTGfW+wHSpPT8QdDEQByEp3QCW0xFFaZi68Q'),
    ('100000000004', 'user03', 0, '$argon2id$v=19$m=65536,t=2,p=1$AyLPgRiXjUPf61EDe4ZKVQ$pL8jiza2Sy6PkfcDuFUXiyimTFEgtUWNEQxAwz+ZCtg');

-- 3. 송금 내역 생성
-- 계좌번호를 조회하여 실제 발급된 내부 계좌 ID를 참조한다.
-- 이미 반영된 과거 거래를 저장하는 시드 데이터이므로 잔액을 다시 변경하지 않는다.
INSERT INTO transfers (sender_account_id, receiver_account_id, amount)
VALUES
    -- test01 → test02
    ((SELECT account_id FROM accounts WHERE account_number = '100000000001'),
     (SELECT account_id FROM accounts WHERE account_number = '100000000003'),
     50000),
    -- test02 → test01
    ((SELECT account_id FROM accounts WHERE account_number = '100000000003'),
     (SELECT account_id FROM accounts WHERE account_number = '100000000002'),
     30000),
    -- test01 → test01 (자기 계좌 간 송금)
    ((SELECT account_id FROM accounts WHERE account_number = '100000000001'),
     (SELECT account_id FROM accounts WHERE account_number = '100000000002'),
     100000);

COMMIT;
