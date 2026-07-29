from fastapi import FastAPI

from app.api.v1.health import router as health_router
from app.database.database import Base, engine
from app.api.v1.auth import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="PrepAI API",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(auth_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to PrepAI API"
    }


