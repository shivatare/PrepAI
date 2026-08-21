from app.services.jd_matcher import match_job_description


resume_skills = [
    "Python",
    "FastAPI",
    "Django",
    "SQL",
    "Git",
    "React"
]


job_description = """
We are looking for a Python Backend Developer.

Requirements:

Python
FastAPI
Django
SQL
Git
Docker
PostgreSQL
AWS
"""


result = match_job_description(
    resume_skills,
    job_description
)


print(result)