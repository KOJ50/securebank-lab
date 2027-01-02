# Backend

## 백엔드 개요

SecureBank Lab의 백엔드는 FastAPI 기반 REST API 서버로 클라이언트의 요청을 처리하고 MySQL 데이터베이스와 연동

## 기술 스택

| 기술              | 역할                                               |
| ----------------- | -------------------------------------------------- |
| Python 3.13       | 백엔드 개발 언어                                   |
| FastAPI           | REST API 구현 및 요청 처리                         |
| Uvicorn           | FastAPI 애플리케이션을 실행하는 ASGI 서버          |
| Pydantic Settings | 환경변수 로드 및 설정값 자료형 검증                |
| SQLAlchemy        | 데이터베이스 연결, Connection Pool 및 Session 관리 |
| PyMySQL           | MySQL과 통신하는 Python 데이터베이스 드라이버      |
| MySQL 8.4 LTS     | 사용자, 계좌 및 송금 데이터 저장                   |
| pytest            | 백엔드 자동화 테스트                               |
| HTTPX             | FastAPI TestClient를 이용한 HTTP 요청 테스트 지원  |
| Pydantic          | API 요청 및 응답 데이터 검증                       |
| argon2-cffi       | Argon2id 기반 비밀번호 해싱 및 검증                |

## API 명세

| HTTP Method | Endpoint             | 설명                                  | 응답 코드     |
| ----------- | -------------------- | ------------------------------------- | ------------- |
| GET         | `/`                  | 기본 API 응답                         | 200           |
| GET         | `/health`            | 백엔드 애플리케이션 실행 상태 확인    | 200           |
| GET         | `/health/db`         | MySQL 연결 및 SQL 실행 가능 여부 확인 | 200, 503      |
| POST        | `/api/auth/register` | 신규 사용자 회원가입                  | 201, 409, 422 |

## 회원가입 및 보안

- Pydantic 기반 회원가입 요청 데이터 검증
- 비밀번호 길이 제한 (10~128자)
- Argon2id 기반 비밀번호 해싱 및 검증
- 중복 사용자 ID 검증 및 데이터베이스 무결성 오류 처리
- 트랜잭션 COMMIT 및 ROLLBACK 처리
- API 응답에서 비밀번호 및 해시값 제외
- Router, Service, Schema, Model 계층 분리

## 테스트

| 테스트 파일              | 설명                                        |
| ------------------------ | ------------------------------------------- |
| `tests/test_health.py`   | 백엔드 상태 확인                            |
| `tests/test_database.py` | 데이터베이스 연결 검증                      |
| `tests/test_models.py`   | ORM 모델 및 관계 검증                       |
| `tests/test_security.py` | 비밀번호 해싱, Salt 및 검증 테스트          |
| `tests/test_auth.py`     | 회원가입, 중복 사용자 및 입력값 검증 테스트 |
