# FastAPI 클래스 불러오기
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database import engine
from app.routers import auth

# API 애플리케이션 객체 생성
app = FastAPI(title="SecureBank Lab API")

# 라우터 등록
app.include_router(auth.router)

# / 경로의 HTTP GET 요청 처리
@app.get("/")
def root():
    return {"message": "SecureBank Lab API"}

# 서버 상태 확인 요청 처리
@app.get("/health")
def health_check():
    return {"status": "ok"}

# DB 상태 확인 요청 처리
@app.get("/health/db")
def health_check_db():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "ok"}
    except SQLAlchemyError:
        raise HTTPException(
        status_code=503,
        detail="Database unavailable"
        )

# FastAPI 예외 처리기 등록
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={"detail": "Invalid request data"}
    )