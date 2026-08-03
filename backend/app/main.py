from fastapi import FastAPI

from app.api.v1.health import router as health_router
from app.api.v1.auth import router as auth_router
from app.api.v1.users import router as users_router
from app.api.v1.profile import router as profile_router
from app.api.v1.resume import router as resume_router

from app.database.database import Base, engine

from app.models.user import User
from app.models.profile import Profile
from app.models.resume import Resume

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="PrepAI API",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(profile_router)
app.include_router(resume_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to PrepAI API"
    }