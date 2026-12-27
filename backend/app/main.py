# FastAPI 클래스 불러오기
from fastapi import FastAPI

# API 애플리케이션 객체 생성
app = FastAPI(title="SecureBank Lab API")

# / 경로의 HTTP GET 요청 처리
@app.get("/")
def root():
    return {"message": "SecureBank Lab API"}

# 서버 상태 확인 요청 처리
@app.get("/health")
def health_check():
    return {"status": "ok"}