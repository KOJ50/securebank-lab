# 환경변수 로드 및 타입 검증 & Pydantic Settings
# pydantic-settings: 외부 설정값을 Python 객체로 가져오고, 정의된 자료형에 맞게 변환 및 검증하는 라이브러리
from pathlib import Path
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

# 프로젝트 루트 경로 설정
# Path(__file__).resolve()의 위치: backend/app/config.py
# .parents[1]의 위치: backend/ , .parents[2]의 위치: securebank-lab/
BASE_DIR = Path(__file__).resolve().parents[2]

# Pydantic Settings 클래스 정의
# # mysql_password 필드는 SecretStr 타입으로 정의하여 출력 시 마스킹하도록 설정
class Settings(BaseSettings):
    app_name: str = "securebank-lab"
    db_host: str
    db_port: int
    mysql_database: str
    mysql_user: str
    mysql_password: SecretStr

    # 읽어올 환경변수 파일 경로 및 인코딩 방식 설정
    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
# 실행 시, Pydantic이 .env 파일을 읽고 검증
# 1. .env 파일에서 환경변수 읽기 => DB_HOST, DB_PORT, MYSQL_DATABASE, MYSQL_USER, MYSQL_PASSWORD
# 2. SettingsConfigDict로 .env 파일 로그 방식 지정
# 3. Settings(BaseSettings)로 환경변수 매핑 및 자료형 검증
# 4. settings 객체 생성 및 접근 => settings.db_host, settings.mysql_password.get_secret_value() 등으로 접근 가능