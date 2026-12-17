from data import STACK
from database import SessionLocal
import models
from sqlalchemy import delete

def seed():
    with SessionLocal() as db:
        db.execute(delete(models.StackLine))
        db.execute(delete(models.StackGroup))

        for position, item in enumerate(STACK):
            group = models.StackGroup(
                id=item["id"],
                category=item["category"],
                position=position,
                lines=[
                    models.StackLine(
                        stack=stack,
                        position=stack_position,
                    )
                    for stack_position, stack in enumerate(item["lines"])
                ],
            )
            db.add(group)
        db.commit()

if __name__ == "__main__":
    seed()