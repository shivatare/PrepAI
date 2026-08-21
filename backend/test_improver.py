from app.services.resume_improver import improve_resume

skills = [
    "Python",
    "FastAPI",
    "Git"
]

education = [
    "M.Sc Computer Science"
]

experience = []

projects = [
    "PrepAI"
]

certifications = []

print(
    improve_resume(
        skills,
        education,
        experience,
        projects,
        certifications
    )
)