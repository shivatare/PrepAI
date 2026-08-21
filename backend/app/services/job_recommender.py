JOB_DATABASE = {
    "Python Backend Developer": [
        "python",
        "fastapi",
        "django",
        "flask",
        "sql",
        "sqlite",
        "postgresql",
        "docker",
        "git"
    ],

    "Machine Learning Engineer": [
        "python",
        "numpy",
        "pandas",
        "scikit-learn",
        "tensorflow",
        "pytorch",
        "machine learning"
    ],

    "Data Analyst": [
        "python",
        "sql",
        "excel",
        "power bi",
        "tableau",
        "pandas"
    ],

    "Frontend Developer": [
        "html",
        "css",
        "javascript",
        "react",
        "angular",
        "vue"
    ],

    "Full Stack Developer": [
        "python",
        "javascript",
        "react",
        "fastapi",
        "django",
        "mysql",
        "git"
    ]
}


def recommend_jobs(skills):
    skills = [skill.lower() for skill in skills]

    scores = []

    for job, required_skills in JOB_DATABASE.items():

        score = 0

        for skill in required_skills:
            if skill in skills:
                score += 1

        scores.append((job, score))

    scores.sort(key=lambda x: x[1], reverse=True)

    recommendations = []

    for job, score in scores:
        if score > 0:
            recommendations.append(job)

    return recommendations[:5]