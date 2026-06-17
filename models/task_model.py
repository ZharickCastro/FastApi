from datetime import datetime

from sqlalchemy import (Column,Integer,String,Text,DateTime,ForeignKey)

from sqlalchemy.orm import relationship

from config.database import Base


class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    status = Column(String(20), default="pending")
    priority = Column(String(20), default="medium")
    owner_id = Column(Integer,ForeignKey("users.id"))
    created_at = Column(DateTime,default=datetime.utcnow)
    updated_at = Column( DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)
    owner = relationship("User",back_populates="tasks")