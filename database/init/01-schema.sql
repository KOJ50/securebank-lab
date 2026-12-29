CREATE TABLE users (
    user_id VARCHAR(30) PRIMARY KEY,
    password_hash VARCHAR(255) NOT NULL,
    username VARCHAR(30) NOT NULL,
    birth DATE NOT NULL
);

CREATE TABLE accounts (
    account_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    account_number VARCHAR(30) NOT NULL UNIQUE,
    user_id VARCHAR(30) NOT NULL,
    balance BIGINT NOT NULL DEFAULT 0,
    account_pin_hash VARCHAR(255) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users (user_id),
    CHECK (balance >= 0)
);

CREATE TABLE transfers (
    transfer_id BIGINT AUTO_INCREMENT PRIMARY KEY ,
    transfer_date DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    sender_account_id BIGINT NOT NULL,
    receiver_account_id BIGINT NOT NULL,
    amount BIGINT NOT NULL,
    FOREIGN KEY (sender_account_id) REFERENCES accounts (account_id),
    FOREIGN KEY (receiver_account_id) REFERENCES accounts (account_id),
    CHECK (amount > 0),
    CHECK (sender_account_id <> receiver_account_id)
);