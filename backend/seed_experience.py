from sqlalchemy import delete
from data import EXPERIENCE
from database import SessionLocal
import models
import schemas

def seed():
    with SessionLocal() as db:
        db.execute(delete(models.Experience))

        for position, item in enumerate(EXPERIENCE):
            fields = schemas.Experience.model_validate(item).model_dump()
            experience = models.Experience(**fields, position=position)
            db.add(experience)
        db.commit()

if __name__ == "__main__":
    seed()