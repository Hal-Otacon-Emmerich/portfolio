import models
import schemas

from fastapi import APIRouter, Depends, HTTPException, UploadFile

from sqlalchemy.orm import Session

from database import get_db
from security import get_current_user
from storage import upload_pdf
from typing import Literal

PROFILE_ID = 1
MAX_RESUME_SIZE = 4 * 1024 * 1024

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

@admin_router.post("/resume/{lang}")
def upload_resume(
    lang: Literal["ru", "en"],
    file: UploadFile,
    db: Session = Depends(get_db)
) -> schemas.Profile:
    profile = get_profile(db)
    data = file.file.read()

    if len(data) > MAX_RESUME_SIZE:
        raise HTTPException(status_code=413, detail="File size is too big.")
    if not data.startswith(b"%PDF-"):
        raise HTTPException(status_code=415, detail="File format is wrong.")

    url = upload_pdf(f"Igor_Smetanin_{lang}.pdf", data)
    profile.resume_url = {**profile.resume_url, lang: url}
    
    db.commit()
    return profile
    

    