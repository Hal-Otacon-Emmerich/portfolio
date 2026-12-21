import models
import schemas

from data import PROJECTS
from sqlalchemy import delete
from database import SessionLocal

def seed():
    with SessionLocal() as db:
        db.execute(delete(models.Project))

        for position, item in enumerate(PROJECTS):
            fields = schemas.ProjectRecord.model_validate(item).model_dump()
            project = models.Project(**fields, position=position)
            db.add(project)
        db.commit()


if __name__ == "__main__":
    seed()