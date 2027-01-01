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

## API 명세

현재 구현된 API는 백엔드 실행 상태 및 데이터베이스 연결 상태를 검증하기 위한 엔드포인트로 구성

| HTTP Method | Endpoint     | 설명                                  | 응답 코드 |
| ----------- | ------------ | ------------------------------------- | --------- |
| GET         | `/`          | 기본 API 응답                         | 200       |
| GET         | `/health`    | 백엔드 애플리케이션 실행 상태 확인    | 200       |
| GET         | `/health/db` | MySQL 연결 및 SQL 실행 가능 여부 확인 | 200, 503  |
