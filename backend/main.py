import sqlite3
from fastapi import FastAPI, HTTPException

from data import STACK, PROFILE, EXPERIENCE, PROJECTS
from schemas import StackGroup, Profile, Experience, ProjectSummary, ProjectRecord, ProjectDetail
app = FastAPI(title="Portfolio API")

def connect_db():
    conn = sqlite3.connect("portfolio.db")
    conn.execute("PRAGMA foreign_keys = 1")
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/stack")
def get_stack_group() -> list[StackGroup]:
    """Get Stack list"""
    db = connect_db()
    try:
        stacks = db.execute("""
            SELECT stack_groups.id, stack_groups.category, stack_groups.position, stack_lines.stack 
            FROM stack_groups
            LEFT JOIN stack_lines ON group_id = id
            ORDER BY stack_groups.position, stack_lines.position ASC; 
        """).fetchall()

        groups = {}
        for row in stacks:
            if row["id"] not in groups:
                groups[row["id"]] = {
                    "id": row["id"],
                    "category": row["category"],
                    "position": row["position"],
                    "lines": []
                }
            if row["stack"] is not None:
                groups[row["id"]]["lines"].append(row["stack"])
        return list(groups.values())
    finally:
        db.close()

@app.get("/api/stack/{group_id}")
def get_stack(group_id: str) -> StackGroup:
    """Get stack by id"""
    db = connect_db()

    try:
        stack = db.execute(
            """
                SELECT stack_groups.id, stack_groups.category, stack_groups.position, stack_lines.stack
                FROM stack_groups
                LEFT JOIN stack_lines ON group_id = id 
                WHERE stack_groups.id = ?
                ORDER BY stack_groups.position, stack_lines.position ASC;
            """, (group_id,)
        ).fetchall()

        if not stack:
            raise HTTPException(status_code=404, detail="Stack group not found")
        
        return {
            "id": stack[0]["id"],
            "category": stack[0]["category"],
            "position": stack[0]["position"],
            "lines": [row["stack"] for row in stack if row["stack"] is not None]
        }
    finally:
        db.close()

@app.get("/api/profile")
def get_profile() -> Profile:
    return PROFILE

@app.get("/api/experience")
def get_experience() -> list[Experience]:
    return EXPERIENCE

@app.get("/api/projects")
def get_projects() -> list[ProjectSummary]:
    result = []
    for raw in PROJECTS:
        record = ProjectRecord.model_validate(raw)
        fields = record.model_dump(exclude={"detail"})
        summary = ProjectSummary(**fields, has_detail=record.detail is not None)
        result.append(summary)
    return result

@app.get("/api/projects/{slug}")
def get_project(slug: str) -> ProjectDetail:
    result = [project for project in PROJECTS if project["slug"] == slug]
    if not result:
        raise HTTPException(status_code=404, detail="Project not found")

    raw = result[0]
    record = ProjectRecord.model_validate(raw)

    if record.detail is None:
        raise HTTPException(status_code=404, detail="Project not found")
    
    card = record.model_dump(exclude={"detail"})
    schema = record.detail.model_dump()
    return ProjectDetail(**card, **schema, has_detail=True)
