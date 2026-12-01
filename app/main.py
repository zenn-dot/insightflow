from app.routers import auth
from fastapi import FastAPI
from app.routers import projects
from app.core.config import settings
from app.routers import tasks
from app.routers import auth

app = FastAPI(
    title=settings.APP_NAME,
    description="Project Management and Analytics API",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(tasks.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to InsightFlow API",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
