from fastapi import FastAPI
from routers import stack, profile, experience, projects, auth

from fastapi.middleware.cors import CORSMiddleware
from config import settings

app = FastAPI(title="Portfolio API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_methods=["*"],
    allow_headers=["*"],
)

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