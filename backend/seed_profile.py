from data import PROFILE
from database import SessionLocal
import models
import schemas

PROFILE_ID = 1

def seed():
    with SessionLocal() as db:
        fields = schemas.Profile.model_validate(PROFILE).model_dump()
        db.merge(models.Profile(id=PROFILE_ID, **fields))
        db.commit()

if __name__ == "__main__":
    seed()