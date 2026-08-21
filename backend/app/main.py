from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.health import router as health_router
from app.api.v1.auth import router as auth_router
from app.api.v1.users import router as users_router
from app.api.v1.profile import router as profile_router
from app.api.v1.resume import router as resume_router
from app.api.v1.analysis import router as analysis_router

from app.database.database import Base, engine

from app.models.user import User
from app.models.profile import Profile
from app.models.resume import Resume


# =====================================
# CREATE FASTAPI APPLICATION
# =====================================

app = FastAPI(
    title="PrepAI API",
    version="1.0.0"
)


# =====================================
# CORS CONFIGURATION
# =====================================

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)


# =====================================
# DATABASE
# =====================================

Base.metadata.create_all(bind=engine)


# =====================================
# ROUTERS
# =====================================

app.include_router(health_router)

app.include_router(auth_router)

app.include_router(users_router)

app.include_router(profile_router)

app.include_router(resume_router)

app.include_router(analysis_router)


# =====================================
# ROOT
# =====================================

@app.get("/")
def root():

    return {
        "message": "Welcome to PrepAI API"
    }