import schemas
from data import EXPERIENCE, PROFILE, PROJECTS

def as_json(schema, raw):
    return schema.model_validate(raw).model_dump(by_alias=True)

EXPERIENCE_1 = as_json(schemas.Experience, EXPERIENCE[0])          # E-001
EXPERIENCE_2 = as_json(schemas.Experience, EXPERIENCE[1])          # E-002
PROFILE_1 = as_json(schemas.Profile, PROFILE)
PROJECT_FULL = as_json(schemas.ProjectRecord, PROJECTS[0])         # со схемой
PROJECT_DRAFT = {**PROJECT_FULL, "slug": "project-03", "detail": None}