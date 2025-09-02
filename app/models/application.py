from datetime import datetime
import uuid
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from ..db.database import Base


class Applications(Base):
    __tablename__ = "applications"

    id = Column(String(100), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(100), ForeignKey("user.id"), nullable=False)
    job_id = Column(String(100), ForeignKey("jobs.id"), nullable=False)

    proposal = Column(Text, nullable=False)
    price_offer = Column(Integer)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="applications", foreign_keys=[user_id])
    job = relationship("Job", back_populates="applications")
