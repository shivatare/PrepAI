from app.services.job_recommender import recommend_jobs

skills = [
    "Python",
    "FastAPI",
    "SQLite",
    "Git",
    "Docker"
]

print(recommend_jobs(skills))