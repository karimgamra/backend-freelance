from pydantic import BaseModel, Field, HttpUrl
from typing import List, Optional


class CreateProfile(BaseModel):
    # Core Info
    bio: str = Field(min_length=10)
    job_title: str
    skills: List[str]
    experience: str
    years_of_experience: Optional[int] = Field(default=None, ge=0)

    # Rates & Availability
    hourly_rate: Optional[float] = Field(default=None, ge=0)
    available: Optional[bool] = True
    availability_schedule: Optional[str] = None
    timezone: Optional[str] = None

    # Location
    location: Optional[str] = None
    remote_only: Optional[bool] = False
    relocation: Optional[bool] = False

    # Languages
    languages: str

    # Online presence
    portfolio_links: Optional[str] = None
    github_url: Optional[HttpUrl] = None
    linkedin_url: Optional[HttpUrl] = None
    personal_website: Optional[HttpUrl] = None

    # Preferences
    preferred_contract_type: Optional[str] = None
    specialties: Optional[List[str]] = None
    tools: Optional[List[str]] = None


class UpdateProfile(BaseModel):
    # Core Info
    bio: Optional[str] = Field(default=None, min_length=10)
    job_title: Optional[str] = None
    skills: Optional[List[str]] = None
    experience: Optional[str] = None
    years_of_experience: Optional[int] = Field(default=None, ge=0)

    # Rates & Availability
    hourly_rate: Optional[float] = Field(default=None, ge=0)
    available: Optional[bool] = None
    availability_schedule: Optional[str] = None
    timezone: Optional[str] = None

    # Location
    location: Optional[str] = None
    remote_only: Optional[bool] = None
    relocation: Optional[bool] = None

    # Languages
    languages: Optional[List[str]] = None

    # Online presence
    portfolio_links: Optional[str] = None
    github_url: Optional[HttpUrl] = None
    linkedin_url: Optional[HttpUrl] = None
    personal_website: Optional[HttpUrl] = None

    # Preferences
    preferred_contract_type: Optional[str] = None
    specialties: Optional[List[str]] = None
    tools: Optional[List[str]] = None


class SearchFreelancerParams(BaseModel):
    skill: Optional[str] = Field(None, description="Comma-separated list of skills")
    languages: Optional[str] = None
    specialties: Optional[str] = None
    tools: Optional[str] = None

    location: Optional[str] = None
    available: Optional[bool] = None

    min_rate: Optional[float] = None
    max_rate: Optional[float] = None

    sort_by: Optional[str] = Field(None, description="Sort by rate, score, etc.")
    sort_order: Optional[str] = Field("asc", description="asc or desc")

    limit: int = Field(10, ge=1, le=100)
    offset: int = Field(0, ge=0)
