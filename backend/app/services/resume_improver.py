def improve_resume(
    skills,
    education,
    experience,
    projects,
    certifications
):
    suggestions = []

    if len(skills) < 8:
        suggestions.append(
            "Add more technical skills related to your target job."
        )

    if not experience:
        suggestions.append(
            "Include internship or work experience."
        )

    if len(projects) < 2:
        suggestions.append(
            "Add at least two strong real-world projects."
        )

    if not certifications:
        suggestions.append(
            "Add certifications such as AWS, Azure, Google Cloud, Oracle, or Microsoft."
        )

    if not education:
        suggestions.append(
            "Add your education details."
        )

    github_skills = [
        "Git",
        "GitHub"
    ]

    if not any(skill in skills for skill in github_skills):
        suggestions.append(
            "Mention Git and GitHub experience."
        )

    if "Docker" not in skills:
        suggestions.append(
            "Learning Docker will improve backend job opportunities."
        )

    if not suggestions:
        suggestions.append(
            "Excellent resume. Only minor formatting improvements are recommended."
        )

    return suggestions