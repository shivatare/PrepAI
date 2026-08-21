from app.services.role_matcher import match_role


resume_skills = [
    "AWS",
    "CSS",
    "Django",
    "Git",
    "GitHub",
    "HTML",
    "Java",
    "MySQL",
    "NumPy",
    "Pandas",
    "PyTorch",
    "Python",
    "SQLite",
    "Scikit-learn"
]


result = match_role(
    resume_skills,
    "Python Backend Developer"
)


print("\n================ ROLE MATCH TEST ================")

print(
    "Target Role:",
    result["target_role"]
)

print(
    "Match Score:",
    result["match_score"],
    "%"
)

print(
    "Match Level:",
    result["match_level"]
)

print(
    "Required Skills:",
    result["total_required_skills"]
)

print(
    "Matched Skills:",
    result["matched_count"]
)

print(
    "Missing Skills:",
    result["missing_count"]
)


print("\nMatched Skills:")

for skill in result["matched_skills"]:
    print("  ✓", skill)


print("\nMissing Skills:")

for skill in result["missing_skills"]:
    print("  ✕", skill)


print("\nRecommendations:")

for recommendation in result["recommendations"]:
    print("  →", recommendation)


print("=================================================\n")