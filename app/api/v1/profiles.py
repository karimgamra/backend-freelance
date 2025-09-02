from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from ...db.dependencies.get_db import get_db
from ...schemas.profile import CreateProfile, UpdateProfile, SearchFreelancerParams
from .auth import get_current_user
from ...models.user import User
from ...models.profile import Profile
from ...utils.crud import (
    create_instance,
    get_instance_or_404,
    update_instance,
    delete_instance,
)
from typing import Optional
from sqlalchemy import or_

router = APIRouter()


def get_user_profile(user: User, db: Session) -> Profile:
    profile = db.query(Profile).filter(Profile.user_id == user.id).first()
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Profile not found for the user",
        )
    return profile


@router.post("/profile")
def create_profile(
    profile: CreateProfile,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    existing_profile = db.query(Profile).filter(Profile.user_id == user.id).first()
    if existing_profile:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already has a profile",
        )

    try:
        skills_str = ",".join(profile.skills)
        profile_data = profile.dict(exclude={"skills"})
        new_profile = create_instance(
            db, Profile, user_id=user.id, skills=skills_str, **profile_data
        )
        return {
            "message": "Profile created successfully",
            "profile_id": new_profile.id,
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Internal server error: {e}")


@router.get("/profile")
def get_my_profile(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    profile = get_instance_or_404(db, Profile)
    return {
        "bio": profile.bio,
        "skills": profile.skills.split(",") if profile.skills else [],
        "experience": profile.experience,
        "location": profile.location,
        "hourly_rate": profile.hourly_rate,
        "available": profile.available,
    }


@router.put("/profile")
def update_profile(
    update_profile: UpdateProfile,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    profile = get_user_profile(user, db)
    update_data = update_profile.dict(exclude_unset=True)

    if "skills" in update_data:
        update_data["skills"] = ",".join(update_data["skills"])

    updated_profile = update_instance(db, profile, update_data)

    return {"message": "Profile updated successfully", "profile_id": updated_profile.id}


@router.delete("/profile")
def delete_user_profile(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    profile = get_user_profile(user, db)
    delete_instance(db, profile)
    return {"message": "Profile deleted successfully"}


def apply_filters(query, params: SearchFreelancerParams):
    from sqlalchemy import or_

    if params.skill:
        skills = [s.strip().lower() for s in params.skill.split(",")]
        query = query.filter(or_(*[Profile.skills.ilike(f"%{s}%") for s in skills]))

    if params.languages:
        langs = [l.strip().lower() for l in params.languages.split(",")]
        query = query.filter(or_(*[Profile.languages.ilike(f"%{l}%") for l in langs]))

    if params.specialties:
        specs = [s.strip().lower() for s in params.specialties.split(",")]
        query = query.filter(or_(*[Profile.specialties.ilike(f"%{s}%") for s in specs]))

    if params.tools:
        tools = [t.strip().lower() for t in params.tools.split(",")]
        query = query.filter(or_(*[Profile.tools.ilike(f"%{t}%") for t in tools]))

    if params.location:
        query = query.filter(Profile.location.ilike(f"%{params.location}%"))

    if params.available is not None:
        query = query.filter(Profile.available == params.available)

    if params.min_rate is not None:
        query = query.filter(Profile.hourly_rate >= params.min_rate)

    if params.max_rate is not None:
        query = query.filter(Profile.hourly_rate <= params.max_rate)

    return query


@router.get("/freelancers/search")
def search_freelancers(
    params: SearchFreelancerParams = Depends(),
    db: Session = Depends(get_db),
    # user=Depends(get_current_user),
):

    # if user.role not in ("client", "admin"):
    #     raise HTTPException(
    #         status_code=status.HTTP_403_FORBIDDEN, detail="Access denied"
    #     )

    query = db.query(Profile)
    query = apply_filters(query, params)
    sort_map = {
        "hourly_rate": Profile.hourly_rate,
        "profile_score": Profile.profile_score,
        "available": Profile.available,
        "location": Profile.location,
    }

    sort_column = sort_map.get(params.sort_by)
    if sort_column is not None:
        if params.sort_order == "desc":
            query = query.order_by(sort_column.desc())
        else:
            query = query.order_by(sort_column.asc())

    total = query.count()
    results = query.offset(params.offset).limit(params.limit).all()

    response = [
        {
            "name": r.user.name,
            "email": r.user.email,
            "bio": r.bio,
            "skills": r.skills.split(",") if r.skills else [],
            "portfolio_links": r.portfolio_links,
            "location": r.location,
            "hourly_rate": r.hourly_rate,
            "available": r.available,
        }
        for r in results
    ]

    return {
        "total": total,
        "limit": params.limit,
        "offset": params.offset,
        "freelancers": response,
    }
