import models
import schemas

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy import select, func
from sqlalchemy.orm import Session

from database import get_db
from security import get_current_user

router = APIRouter(prefix="/api", tags=["experience"])

admin_router = APIRouter(
    prefix="/api/admin",
    tags=["experience"],
    dependencies=[Depends(get_current_user)],
)

@router.get("/experience")
def get_experience(db: Session = Depends(get_db)) -> list[schemas.Experience]:
    experience = db.scalars(
        select(models.Experience)
        .order_by(models.Experience.position)
    ).all()

    return [schemas.Experience.model_validate(row, from_attributes=True) for row in experience]

@admin_router.get("/experience")
def get_experience_all(db: Session = Depends(get_db)) -> list[schemas.Experience]:
    return get_experience(db)

@admin_router.get("/experience/{item_id}")
def get_experience_by_id(item_id: str, db: Session = Depends(get_db)) -> schemas.Experience:
    experience = db.get(models.Experience, item_id)
    if experience is None:
        raise HTTPException(status_code=404, detail="Experience not found.")
    
    return experience

@admin_router.post("/experience", status_code=201)
def create_experience(body: schemas.Experience, db: Session = Depends(get_db)) -> schemas.Experience:
    check_experience_id = db.get(models.Experience, body.id)
    if check_experience_id is not None:
        raise HTTPException(status_code=409, detail="ID is taken!")
    
    get_position = db.scalar(select(func.max(models.Experience.position)))
    row = models.Experience(**body.model_dump(), position=get_position + 1 if get_position is not None else 0)
    db.add(row)
    db.commit()    
    return row

@admin_router.put("/experience/order")
def experience_order(body: schemas.ListIDs, db: Session = Depends(get_db)) -> list[schemas.Experience]:
    experience_ids = db.scalars(select(models.Experience.id)).all()
    set_new_order = set(body.ids)
    set_old_order = set(experience_ids)

    if set_old_order != set_new_order or len(body.ids) != len(experience_ids):
        raise HTTPException(status_code=400, detail="Invalid ID group.")

    for position, experience_id in enumerate(body.ids):
        experience = db.get(models.Experience, experience_id)
        experience.position = position
    db.commit()
    return get_experience_all(db)

@admin_router.put("/experience/{item_id}")
def edit_experience_by_id(body: schemas.Experience, item_id: str, db: Session = Depends(get_db)) -> schemas.Experience:
    experience = db.scalar(
        select(models.Experience)
        .where(models.Experience.id == item_id))

    if experience is None:
        raise HTTPException(status_code=404, detail="Experience not found.")

    if item_id != body.id:
        find_duplicate = db.get(models.Experience, body.id)
        if find_duplicate is not None:
            raise HTTPException(status_code=409, detail="ID is taken.")
    
    for key, value in body.model_dump().items():
        setattr(experience, key, value)

    db.commit()
    return experience

@admin_router.delete("/experience/{item_id}", status_code=204)
def delete_experience(item_id: str, db: Session = Depends(get_db)) -> None:
    experience = db.get(models.Experience, item_id)
    if experience is None:
        raise HTTPException(status_code=404, detail="Experience not found.")

    db.delete(experience)
    db.commit()