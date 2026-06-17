from datetime import datetime                                    # Línea 1
from sqlalchemy import String, Boolean, DateTime, func           # Línea 3
from sqlalchemy.orm import Mapped, mapped_column, relationship                # Línea 4

from config.database import Base                                 # Línea 6


class User(Base):                                                # Línea 9
    __tablename__ = "users"                                      # Línea 10

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)          # Línea 12
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)  # Línea 13
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)            # Línea 14
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)      # Línea 15
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)                 # Línea 16
    role: Mapped[str] = mapped_column(String(50), default="user")                  # Línea 17
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())  # Línea 18
    tasks = relationship("Task",back_populates="owner")