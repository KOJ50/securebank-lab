from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import settings

engine = create_engine(
    URL.create(
        "mysql+pymysql",
        username=settings.mysql_user,
        password=settings.mysql_password.get_secret_value(),
        host=settings.db_host,
        port=settings.db_port,
        database=settings.mysql_database
    ),
    pool_pre_ping=True,
    echo=False
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

# FastAPI에서 API 요청마다 Session을 생성하고 사용이 끝나면 닫을 수 있도록 함수로 정의
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# SQLAlchemy ORM의 공통 Base 클래스 정의
class Base(DeclarativeBase):
    pass
