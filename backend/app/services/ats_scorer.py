def calculate_ats_score(
    skills: list[str],
    education: list[str],
    experience: list[str],
    projects: list[str] | None = None,
    certifications: list[str] | None = None
):
    """
    Dynamic ATS scoring engine.

    Total = 100

    Skills          = 20
    Education       = 15
    Experience      = 20
    Projects        = 20
    Certifications  = 10
    Completeness    = 10
    Keywords        = 5
    """

    projects = projects or []
    certifications = certifications or []

    feedback = []

    # =========================================================
    # 1. SKILLS — 20
    # =========================================================

    normalized_skills = {
        skill.strip().lower()
        for skill in skills
        if skill.strip()
    }

    skill_count = len(normalized_skills)

    if skill_count >= 12:
        skills_score = 20
        feedback.append("Excellent technical skill coverage.")

    elif skill_count >= 9:
        skills_score = 17
        feedback.append("Strong technical skill coverage.")

    elif skill_count >= 6:
        skills_score = 14
        feedback.append(
            "Good technical skills, but more relevant skills could strengthen the resume."
        )

    elif skill_count >= 3:
        skills_score = 10
        feedback.append(
            "Your technical skill section needs improvement."
        )

    elif skill_count > 0:
        skills_score = 5
        feedback.append(
            "Add more relevant technical skills."
        )

    else:
        skills_score = 0
        feedback.append(
            "No technical skills detected."
        )

    # =========================================================
    # 2. EDUCATION — 15
    # =========================================================

    education_count = len({
        item.strip().lower()
        for item in education
        if item.strip()
    })

    if education_count >= 2:
        education_score = 15
        feedback.append(
            "Education section is well represented."
        )

    elif education_count == 1:
        education_score = 10
        feedback.append(
            "Education section found."
        )

    else:
        education_score = 0
        feedback.append(
            "Education section is missing."
        )

    # =========================================================
    # 3. EXPERIENCE — 20
    # =========================================================

    experience_count = len([
        item for item in experience
        if item.strip()
    ])

    if experience_count >= 3:
        experience_score = 20
        feedback.append(
            "Strong professional experience section."
        )

    elif experience_count == 2:
        experience_score = 17
        feedback.append(
            "Good professional experience."
        )

    elif experience_count == 1:
        experience_score = 12
        feedback.append(
            "Professional experience detected. Add measurable achievements."
        )

    else:
        experience_score = 0
        feedback.append(
            "No professional experience detected. "
            "Consider adding internships, freelance work, "
            "open-source contributions, or relevant practical experience."
        )

    # =========================================================
    # 4. PROJECTS — 20
    # =========================================================

    valid_projects = []

    ignored_fragments = [
        "real-time applications",
        "developed",
        "implemented",
        "built",
        "designed",
        "created"
    ]

    for project in projects:

        project = project.strip()

        if not project:
            continue

        # Ignore obvious description fragments
        if any(
            fragment in project.lower()
            for fragment in ignored_fragments
        ):
            continue

        valid_projects.append(project)

    project_count = len(valid_projects)

    if project_count >= 4:
        projects_score = 20
        feedback.append(
            "Excellent project portfolio."
        )

    elif project_count == 3:
        projects_score = 18
        feedback.append(
            "Strong project portfolio."
        )

    elif project_count == 2:
        projects_score = 15
        feedback.append(
            "Good project portfolio."
        )

    elif project_count == 1:
        projects_score = 10
        feedback.append(
            "Add more strong real-world projects."
        )

    else:
        projects_score = 0
        feedback.append(
            "No valid projects detected."
        )

    # =========================================================
    # 5. CERTIFICATIONS — 10
    # =========================================================

    certification_count = len([
        cert for cert in certifications
        if cert.strip()
    ])

    if certification_count >= 3:
        certifications_score = 10
        feedback.append(
            "Excellent certification profile."
        )

    elif certification_count == 2:
        certifications_score = 8
        feedback.append(
            "Good certification profile."
        )

    elif certification_count == 1:
        certifications_score = 5
        feedback.append(
            "Consider adding another certification relevant to your target role."
        )

    else:
        certifications_score = 0
        feedback.append(
            "No certifications detected."
        )

    # =========================================================
    # 6. COMPLETENESS — 10
    # =========================================================

    sections_present = 0

    if skills:
        sections_present += 1

    if education:
        sections_present += 1

    if experience:
        sections_present += 1

    if valid_projects:
        sections_present += 1

    if certifications:
        sections_present += 1

    completeness_score = sections_present * 2

    # =========================================================
    # 7. ATS KEYWORDS — 5
    # =========================================================

    high_value_skills = {
        "python",
        "java",
        "javascript",
        "typescript",
        "sql",
        "mysql",
        "postgresql",
        "mongodb",
        "django",
        "flask",
        "fastapi",
        "react",
        "node.js",
        "node",
        "aws",
        "azure",
        "docker",
        "kubernetes",
        "git",
        "github",
        "pandas",
        "numpy",
        "scikit-learn",
        "pytorch",
        "machine learning",
        "deep learning"
    }

    matched_keywords = (
        normalized_skills
        .intersection(high_value_skills)
    )

    keyword_count = len(matched_keywords)

    if keyword_count >= 8:
        keywords_score = 5

    elif keyword_count >= 5:
        keywords_score = 4

    elif keyword_count >= 3:
        keywords_score = 3

    elif keyword_count >= 1:
        keywords_score = 1

    else:
        keywords_score = 0

    # =========================================================
    # TOTAL
    # =========================================================

    total_score = (
        skills_score
        + education_score
        + experience_score
        + projects_score
        + certifications_score
        + completeness_score
        + keywords_score
    )

    total_score = min(total_score, 100)

    # =========================================================
    # SCORE BREAKDOWN
    # =========================================================

    score_breakdown = {
        "skills": skills_score,
        "education": education_score,
        "experience": experience_score,
        "projects": projects_score,
        "certifications": certifications_score,
        "completeness": completeness_score,
        "keywords": keywords_score
    }

    return total_score, feedback, score_breakdown