from sqlalchemy import create_engine                     # Línea 1
from sqlalchemy.orm import sessionmaker, DeclarativeBase  # Línea 2

from config.settings import DATABASE_URL                  # Línea 4

engine = create_engine(
    DATABASE_URL,
    echo=True,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(                              # Línea 8
    autocommit=False,
    autoflush=False,
    bind=engine
)


class Base(DeclarativeBase):                              # Línea 14
    pass


def get_db():                                             # Línea 18
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()