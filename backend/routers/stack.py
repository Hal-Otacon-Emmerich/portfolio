import models
import schemas

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy import select, func
from sqlalchemy.orm import Session, selectinload

from database import get_db
from security import get_current_user

router = APIRouter(prefix="/api", tags=["stack"])

admin_router = APIRouter(
    prefix="/api/admin",
    tags=["stack"],
    dependencies=[Depends(get_current_user)],
)

def to_schema(item: models.StackGroup) -> schemas.StackGroup:
    return schemas.StackGroup(
            id=item.id,
            category=item.category,
            lines=[line.name for line in item.lines]
        )

@router.get("/stack")
def get_stack_group(db: Session = Depends(get_db)) -> list[schemas.StackGroup]:
    group = db.scalars(
            select(models.StackGroup)
            .options(selectinload(models.StackGroup.lines))
            .order_by(models.StackGroup.position)
        ).all()
    return [to_schema(g) for g in group]

@router.get("/stack/{group_id}")
def get_stack(group_id: str, db: Session = Depends(get_db)) -> schemas.StackGroup:
    group = db.get(models.StackGroup, group_id)

    if group is None:
        raise HTTPException(status_code=404, detail="Group is not found")
    
    return to_schema(group)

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