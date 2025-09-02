from sqlalchemy import Boolean, Float, Integer, String, Column, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.db.database import Base
import uuid


class Profile(Base):

    __tablename__ = "profiles"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("user.id"), unique=True, nullable=False)

    # Core Info
    bio = Column(Text, nullable=False)
    job_title = Column(String(100), nullable=False)
    skills = Column(String(1000), nullable=False)
    experience = Column(String(100), nullable=False)
    years_of_experience = Column(Integer, nullable=True)

    # Rates & Availability
    hourly_rate = Column(Float, nullable=True)
    available = Column(Boolean, default=True)
    availability_schedule = Column(String(100), nullable=True)
    timezone = Column(String(50), nullable=True)

    # Location
    location = Column(String(100), nullable=True)
    remote_only = Column(Boolean, default=False)
    relocation = Column(Boolean, default=False)

    # Languages
    languages = Column(String(200), nullable=False)
    # Online presence
    portfolio_links = Column(String(300), nullable=True)
    github_url = Column(String(200), nullable=True)
    linkedin_url = Column(String(200), nullable=True)
    personal_website = Column(String(200), nullable=True)

    # Preferences
    preferred_contract_type = Column(String(50), nullable=True)
    specialties = Column(String(200), nullable=True)
    tools = Column(String(300), nullable=True)

    # Reputation (optional: could also live in another table)
    average_rating = Column(Float, nullable=True)
    total_reviews = Column(Integer, default=0)

    # Admin / Platform specific
    verified = Column(Boolean, default=False)
    profile_score = Column(Float, nullable=True)

    user = relationship("User", back_populates="profile")
