import models
import schemas

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy import select, func
from sqlalchemy.orm import Session

from database import get_db
from security import get_current_user

router = APIRouter(prefix="/api", tags=["projects"])

admin_router = APIRouter(
    prefix="/api/admin",
    tags=["projects"],
    dependencies=[Depends(get_current_user)],
)

@router.get("/projects")
def get_projects(db: Session = Depends(get_db)) -> list[schemas.ProjectSummary]:
    projects = db.scalars(
        select(models.Project)
        .order_by(models.Project.position)
    ).all()
    
    result = []
    for raw in projects:
        record = schemas.ProjectRecord.model_validate(raw, from_attributes=True)
        fields = record.model_dump(exclude={"detail"})
        summary = schemas.ProjectSummary(**fields, has_detail=record.detail is not None)
        result.append(summary)
    return result

@router.get("/projects/{slug}")
def get_project(slug: str, db: Session = Depends(get_db)) -> schemas.ProjectDetail:
    project = db.get(models.Project, slug)
    if not project or project.detail is None:
        raise HTTPException(status_code=404, detail="Project not found")
    
    record = schemas.ProjectRecord.model_validate(project, from_attributes=True)
    card = record.model_dump(exclude={"detail"})
    schema = record.detail.model_dump()
    return schemas.ProjectDetail(**card, **schema, has_detail=True)

@admin_router.get("/projects")
def get_project_admin_all(db: Session = Depends(get_db)) -> list[schemas.ProjectRecord]:
    projects = db.scalars(select(models.Project).order_by(models.Project.position)).all()
    return [schemas.ProjectRecord.model_validate(row, from_attributes=True) for row in projects]


@admin_router.get("/projects/{slug}")
def get_project_admin_by_id(slug: str, db: Session = Depends(get_db)) -> schemas.ProjectRecord:
    project = db.get(models.Project, slug)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    return project

@admin_router.post("/projects", status_code=201)
def create_project(body: schemas.ProjectRecord, db: Session = Depends(get_db)) -> schemas.ProjectRecord:
    check_project_id = db.get(models.Project, body.slug)
    if check_project_id is not None:
        raise HTTPException(status_code=409, detail="ID is taken!")
    
    get_position = db.scalar(select(func.max(models.Project.position)))
    row = models.Project(**body.model_dump(), position=get_position + 1 if get_position is not None else 0)
    db.add(row)
    db.commit()    
    return row

@admin_router.put("/projects/order")
def project_order(body: schemas.ListIDs, db: Session = Depends(get_db)) -> list[schemas.ProjectRecord]:
    project_ids = db.scalars(
        select(models.Project.slug)
        .order_by(models.Project.position)
    ).all()
    set_new_order = set(body.ids)
    set_old_order = set(project_ids)

    if set_old_order != set_new_order or len(body.ids) != len(project_ids):
        raise HTTPException(status_code=400, detail="Invalid ID group.")

    for position, slug in enumerate(body.ids):
        project = db.get(models.Project, slug)
        project.position = position
    db.commit()
    return get_project_admin_all(db)

@admin_router.put("/projects/{slug}")
def edit_project_by_id(body: schemas.ProjectRecord, slug: str, db: Session = Depends(get_db)) -> schemas.ProjectRecord:
    project = db.get(models.Project, slug)

    if project is None:
        raise HTTPException(status_code=404, detail="Project not found.")

    if slug != body.slug:
        find_duplicate = db.get(models.Project, body.slug)
        if find_duplicate is not None:
            raise HTTPException(status_code=409, detail="ID is taken.")
    
    for key, value in body.model_dump().items():
        setattr(project, key, value)

    db.commit()
    return project

@admin_router.delete("/projects/{slug}", status_code=204)
def delete_project(slug: str, db: Session = Depends(get_db)) -> None:
    project = db.get(models.Project, slug)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found.")

    db.delete(project)
    db.commit()