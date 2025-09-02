from fastapi import FastAPI
from loguru import logger

from app.middleware.logging_middleware import LoggingMiddleware
from .api.v1 import users, profiles, jobs, applications
from .db.database import Base, engine
from app.middleware.redis import RateLimitMiddleware
from app.api.v1 import ClientDashboard

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(RateLimitMiddleware)
app.add_middleware(LoggingMiddleware)

logger.info("FastAPI App started with Loguru Let's Do It Man")


app.include_router(users.router, prefix="/app/api/v1/users", tags=["users"])
app.include_router(profiles.router, prefix="/app/api/v1/profiles", tags=["profiles"])
app.include_router(jobs.router, prefix="/app/api/v1/jobs", tags=["jobs"])
app.include_router(
    ClientDashboard.router,
    prefix="/app/api/v1/ClientDashboard",
    tags=["ClientDashboard"],
)


app.include_router(
    applications.router,
    prefix="/app/api/v1/applications",
    tags=["applications"],
)
