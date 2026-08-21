from app.services.ats_scorer import calculate_ats_score

skills = [
    "Python",
    "FastAPI",
    "Docker",
    "Git",
    "SQLite",
    "React",
    "AWS",
    "CSS",
    "HTML",
    "JavaScript"
]

education = [
    "Master of Science in Computer Science"
]

experience = [
    "Software Developer Intern"
]

score, feedback = calculate_ats_score(
    skills,
    education,
    experience
)

print(score)

print(feedback)