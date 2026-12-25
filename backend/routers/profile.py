import models
import schemas

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from database import get_db
from security import get_current_user

PROFILE_ID = 1

router = APIRouter(prefix="/api", tags=["profile"])

admin_router = APIRouter(
    prefix="/api/admin",
    tags=["profile"],
    dependencies=[Depends(get_current_user)],
)

@router.get("/profile")
def get_profile(db: Session = Depends(get_db)) -> schemas.Profile:
    profile = db.get(models.Profile, PROFILE_ID)
    
    if profile is None:
        raise HTTPException(status_code=404, detail="Profile not found.")

    return profile

@admin_router.get("/profile")
def get_profile_admin(db: Session = Depends(get_db)) -> schemas.Profile:
    return get_profile(db)

@admin_router.put("/profile")
def edit_profile(body: schemas.Profile, db: Session = Depends(get_db)) -> schemas.Profile:
    profile = db.get(models.Profile, PROFILE_ID)

    if profile is None:
        profile = models.Profile(id=PROFILE_ID)
        db.add(profile)

    for key, value in body.model_dump().items():
        setattr(profile, key, value)
    db.commit()
    return profile