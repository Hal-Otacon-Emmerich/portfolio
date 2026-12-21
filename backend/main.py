from typing import Annotated

from fastapi import FastAPI, HTTPException, Depends, status, APIRouter
from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy import select, func
from sqlalchemy.orm import Session, selectinload
from database import get_db

from config import settings
from security import verify_password, create_access_token, get_current_user, TOKEN_LIFETIME_SECONDS

from data import PROJECTS
import models
import schemas

PROFILE_ID = 1

app = FastAPI(title="Portfolio API")

admin_router = APIRouter(
    prefix="/api/admin",
    dependencies=[Depends(get_current_user)]
)

def to_schema(item: models.StackGroup) -> schemas.StackGroup:
    return schemas.StackGroup(
            id=item.id,
            category=item.category,
            lines=[line.name for line in item.lines]
        )

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/stack")
def get_stack_group(db: Session = Depends(get_db)) -> list[schemas.StackGroup]:
    group = db.scalars(
            select(models.StackGroup)
            .options(selectinload(models.StackGroup.lines))
            .order_by(models.StackGroup.position)
        ).all()
    return [to_schema(g) for g in group]

@app.get("/api/stack/{group_id}")
def get_stack(group_id: str, db: Session = Depends(get_db)) -> schemas.StackGroup:
    group = db.get(models.StackGroup, group_id)

    if group is None:
        raise HTTPException(status_code=404, detail="Group is not found")
    
    return to_schema(group)

# admin get
@admin_router.get("/stack")
def get_admin_stack_group(db: Session = Depends(get_db)) -> list[schemas.StackGroup]:
    return get_stack_group(db)

@admin_router.get("/stack/{group_id}")
def get_admin_stack(group_id: str, db: Session = Depends(get_db)) -> schemas.StackGroup:
    return get_stack(group_id, db)

# admin post
@admin_router.post("/stack", status_code=201)
def post_admin_stack(body: schemas.StackGroup, db: Session = Depends(get_db)) -> schemas.StackGroup:
    get_group = db.get(models.StackGroup, body.id)

    if get_group is not None:
        raise HTTPException(status_code=409, detail="ID is taken.")

    group_count = db.scalar(select(func.max(models.StackGroup.position)))

    group = models.StackGroup(
        id=body.id,
        category=body.category,
        position=group_count + 1 if group_count is not None else 0,
        lines=[
            models.StackLine(
                position=line_position,
                name=name
            )
            for line_position, name in enumerate(body.lines)
        ]
    )

    db.add(group)
    db.commit()
    return to_schema(group)

@admin_router.put("/stack/order")
def set_stack_position(body: schemas.ListIDs, db: Session = Depends(get_db)) -> list[schemas.StackGroup]:
    stack_ids = db.scalars(select(models.StackGroup.id)).all()
    set_new_order = set(body.ids)
    set_old_order = set(stack_ids)

    if set_old_order != set_new_order or len(body.ids) != len(stack_ids):
        raise HTTPException(status_code=400, detail="Invalid ID group.")

    for position, stack_id in enumerate(body.ids):
        stack = db.get(models.StackGroup, stack_id)
        stack.position = position
    db.commit()
    return get_stack_group(db)
        
@admin_router.put("/stack/{group_id}")
def set_stack_postion_group(body: schemas.StackGroup, group_id: str, db: Session = Depends(get_db)) -> schemas.StackGroup:
    group = db.scalar(
        select(models.StackGroup)
        .options(selectinload(models.StackGroup.lines))
        .where(models.StackGroup.id == group_id)
    )

    if group is None:
        raise HTTPException(status_code=404, detail="Group not found.")

    if group_id != body.id:
        find_duplicate = db.get(models.StackGroup, body.id)
        if find_duplicate is not None:
            raise HTTPException(status_code=409, detail="ID is taken.")
    
    group.id = body.id
    group.category = body.category
    group.lines=[
        models.StackLine(
            position=line_position,
            name=name
        )
        for line_position, name in enumerate(body.lines)
    ]

    db.commit()
    return to_schema(group)
    
@admin_router.delete("/stack/{group_id}", status_code=204)
def delete_stack_group(group_id: str, db: Session = Depends(get_db)) -> None:
    group = db.get(models.StackGroup, group_id)
    if group is None:
        raise HTTPException(status_code=404, detail="Group not found.")
    db.delete(group)
    db.commit()

# PROFILE

@app.get("/api/profile")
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

# EXPERIENCE

@app.get("/api/experience")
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

# PROJECTS

@app.get("/api/projects")
def get_projects() -> list[schemas.ProjectSummary]:
    result = []
    for raw in PROJECTS:
        record = schemas.ProjectRecord.model_validate(raw)
        fields = record.model_dump(exclude={"detail"})
        summary = schemas.ProjectSummary(**fields, has_detail=record.detail is not None)
        result.append(summary)
    return result

@app.get("/api/projects/{slug}")
def get_project(slug: str) -> schemas.ProjectDetail:
    result = [project for project in PROJECTS if project["slug"] == slug]
    if not result:
        raise HTTPException(status_code=404, detail="Project not found")

    raw = result[0]
    record = schemas.ProjectRecord.model_validate(raw)

    if record.detail is None:
        raise HTTPException(status_code=404, detail="Project not found")
    
    card = record.model_dump(exclude={"detail"})
    schema = record.detail.model_dump()
    return schemas.ProjectDetail(**card, **schema, has_detail=True)

# AUTH

@app.post("/api/auth/login")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]) -> schemas.Token:
    is_password_verified = verify_password(form.password, settings.admin_password_hash)
    if form.username == settings.admin_username and is_password_verified:
        return schemas.Token(
            access_token=create_access_token(form.username),
            token_type="bearer",
            expires_in=TOKEN_LIFETIME_SECONDS
        )
    raise HTTPException(status_code=401, detail="Login or password are incorrect!")

@app.get("/api/auth/me")
def get_me(username: Annotated[str, Depends(get_current_user)]) -> schemas.User:
    return schemas.User(username=username)

app.include_router(admin_router)