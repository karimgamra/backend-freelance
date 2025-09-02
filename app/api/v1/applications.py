from fastapi import status, Depends, HTTPException, APIRouter
from .auth import get_current_user, get_db
from ...models.application import Applications
from ...models.user import User
from ...schemas.application import ApplicationCreate
from ...models.job import Job
from sqlalchemy.orm import Session
from ...utils.crud import create_instance
from loguru import logger

router = APIRouter()


@router.post("/applications")
async def post_applicaton(
    application: ApplicationCreate,
    job_id: str,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if user.role != "freelance":
        logger.warning(f"user {user.name} is a not a freelance to apply for a job")
        raise HTTPException(
            status_code=403, detail="only freelance can apply for a job"
        )
    existing = db.query(Applications).filter_by(job_id=job_id, user_id=user.id).first()
    if existing:
        raise HTTPException(
            status_code=400, detail="You have already applied to this job"
        )

    data = application.dict()
    data["job_id"] = job_id
    data["user_id"] = user.id
    try:
        new_application = create_instance(db, Applications, **data)
        return {"response": new_application}

    except Exception as e:
        logger.error(f"Application creation failed: {e}")
        raise HTTPException(status_code=500, detail="Failed to create application")


@router.get("/applications/me")
def get_all_applications(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    db_user = db.query(User).join(Applications, Applications.user_id == user.id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You don't apply for any job",
        )
    all_job = db.query(Applications).filter(Applications.user_id == db_user.id).all()

    return all_job
