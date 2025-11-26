from sqlalchemy import Column, String, Integer, Text, DateTime, JSON
from app.database import Base
from datetime import datetime
import uuid

class JobDB(Base):
    __tablename__ = "jobs"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    topic = Column(String, index=True)
    status = Column(String, default="pending")
    result = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    error_message = Column(String, nullable=True)
