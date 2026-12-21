
from fastapi import FastAPI
from routers import stack, profile, experience, projects, auth

app = FastAPI(title="Portfolio API")

@app.get("/api/health")
def health():
    return {"status": "ok"}

app.include_router(stack.router)
app.include_router(stack.admin_router)

app.include_router(profile.router)
app.include_router(profile.admin_router)

app.include_router(experience.router)
app.include_router(experience.admin_router)

app.include_router(projects.router)
app.include_router(projects.admin_router)

app.include_router(auth.router)