"""
Job Description Matcher for PrepAI.

Matches the skills extracted from a user's resume
against Required and Preferred skills from a Job Description.

Features:
- Required vs Preferred skill detection
- OR-group support
- Skill aliases
- Direct matches
- Related matches
- Skill-gap detection
- Required score
- Preferred score
- Final weighted score
"""

import re


# ============================================================
# KNOWN SKILLS
# ============================================================

KNOWN_SKILLS = [
    # Programming
    "Python",
    "Java",
    "JavaScript",
    "TypeScript",
    "C++",
    "C#",
    "Bash",

    # Backend
    "Django",
    "FastAPI",
    "Flask",
    "Node.js",
    "REST API",
    "REST APIs",

    # Frontend
    "HTML",
    "CSS",
    "React",
    "Angular",
    "Vue",

    # Databases
    "SQL",
    "MySQL",
    "PostgreSQL",
    "SQLite",
    "MongoDB",
    "Redis",

    # DevOps / Cloud
    "Docker",
    "Kubernetes",
    "Jenkins",
    "CI/CD",
    "Linux",
    "AWS",
    "Azure",
    "Terraform",

    # Version control
    "Git",
    "GitHub",

    # Security
    "JWT",
    "Authentication",
    "Authorization",

    # Architecture
    "Microservices",
    "OOP",
    "Object-Oriented Programming",

    # Background processing
    "Celery",

    # Data / ML
    "NumPy",
    "Pandas",
    "Matplotlib",
    "Seaborn",
    "Scikit-learn",
    "PyTorch",
    "TensorFlow",
    "Machine Learning",
    "Deep Learning",

    # Analytics
    "Excel",
    "Power BI",
    "Tableau",

    # Other
    "Statistics",
]


# ============================================================
# SKILL ALIASES
# ============================================================

SKILL_ALIASES = {

    "rest apis": "rest api",
    "restful api": "rest api",
    "restful": "rest api",
    "restful apis": "rest api",
    "rest": "rest api",

    "node": "node.js",
    "nodejs": "node.js",

    "js": "javascript",
    "ts": "typescript",

    "postgres": "postgresql",

    "sklearn": "scikit-learn",
    "scikit learn": "scikit-learn",

    "ml": "machine learning",
    "dl": "deep learning",

    "object oriented programming": "oop",
    "object-oriented programming": "oop",
    "object oriented": "oop",
    "oop": "oop",

    "ci cd": "ci/cd",
    "continuous integration": "ci/cd",
    "continuous deployment": "ci/cd",

    "powerbi": "power bi",
}


# ============================================================
# RELATED SKILLS
# ============================================================

RELATED_SKILLS = {

    "sql": {
        "sqlite",
        "mysql",
        "postgresql",
    },

    "rest api": {
        "django",
        "fastapi",
        "flask",
        "node.js",
    },

    "machine learning": {
        "scikit-learn",
        "numpy",
        "pandas",
        "pytorch",
        "tensorflow",
    },

    "deep learning": {
        "pytorch",
        "tensorflow",
    },

    "authentication": {
        "jwt",
    },

    "authorization": {
        "jwt",
    },

    "docker": {
        "kubernetes",
    },

    "python": {
        "django",
        "fastapi",
        "flask",
    },
}


# ============================================================
# SKILL DESCRIPTIONS
# ============================================================

RELATED_REASONS = {

    "sql":
        "This technology is commonly used with SQL databases.",

    "rest api":
        "This technology can be used for REST API development.",

    "machine learning":
        "This technology is commonly used in machine learning.",

    "deep learning":
        "This technology is commonly used for deep learning.",

    "authentication":
        "This technology can support authentication.",

    "authorization":
        "This technology can support authorization.",

    "docker":
        "This technology is commonly used with containerized deployments.",

    "python":
        "This technology is commonly used in Python development.",
}


# ============================================================
# NORMALIZE TEXT
# ============================================================

def normalize_text(text: str) -> str:

    if not text:
        return ""

    text = text.lower()

    text = text.replace("–", "-")
    text = text.replace("—", "-")

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# ============================================================
# NORMALIZE SKILL
# ============================================================

def normalize_skill(skill: str) -> str:

    if not skill:
        return ""

    value = normalize_text(skill)

    value = value.replace("-", " ")

    value = re.sub(
        r"\s+",
        " ",
        value
    ).strip()

    return SKILL_ALIASES.get(
        value,
        value
    )


# ============================================================
# SKILL EXISTS
# ============================================================

def skill_exists(
    text: str,
    skill: str
) -> bool:

    normalized_text = normalize_text(text)

    normalized_skill = normalize_skill(skill)

    if not normalized_skill:
        return False

    # Special handling for slash-based skills.
    if normalized_skill == "ci/cd":

        return (
            "ci/cd" in normalized_text
            or "ci cd" in normalized_text
            or "continuous integration" in normalized_text
            or "continuous deployment" in normalized_text
        )

    # Word-boundary matching.
    pattern = (
        r"(?<![a-z0-9])"
        + re.escape(normalized_skill)
        + r"(?![a-z0-9])"
    )

    return bool(
        re.search(
            pattern,
            normalized_text
        )
    )


# ============================================================
# EXTRACT SKILLS FROM TEXT
# ============================================================

def extract_skills_from_text(
    text: str
) -> list[str]:

    if not text:
        return []

    found = []

    for skill in KNOWN_SKILLS:

        if skill_exists(
            text,
            skill
        ):
            canonical = normalize_skill(skill)

            if canonical not in [
                normalize_skill(x)
                for x in found
            ]:
                found.append(skill)

    return found


# ============================================================
# EXTRACT SECTION
# ============================================================

def extract_section(
    text: str,
    section_name: str,
    next_sections: list[str]
) -> str:

    if not text:
        return ""

    source = (
        text
        .replace("\r\n", "\n")
        .replace("\r", "\n")
    )

    start_pattern = (
        r"(?im)^\s*"
        + re.escape(section_name)
        + r"\s*:?\s*$"
    )

    start_match = re.search(
        start_pattern,
        source
    )

    if not start_match:
        return ""

    start = start_match.end()

    end = len(source)

    for next_section in next_sections:

        if (
            next_section.lower()
            == section_name.lower()
        ):
            continue

        next_pattern = (
            r"(?im)^\s*"
            + re.escape(next_section)
            + r"\s*:?\s*$"
        )

        next_match = re.search(
            next_pattern,
            source[start:]
        )

        if next_match:

            possible_end = (
                start
                + next_match.start()
            )

            end = min(
                end,
                possible_end
            )

    return source[start:end].strip()


# ============================================================
# FIND SECTION EVEN WHEN JD IS FLATTENED
# ============================================================

def extract_flattened_section(
    text: str,
    section_name: str,
    next_sections: list[str]
) -> str:

    if not text:
        return ""

    source = normalize_text(text)

    section_pattern = (
        re.escape(section_name.lower())
        + r"\s*:"
    )

    match = re.search(
        section_pattern,
        source
    )

    if not match:
        return ""

    start = match.end()

    end = len(source)

    for next_section in next_sections:

        pattern = (
            re.escape(next_section.lower())
            + r"\s*:"
        )

        next_match = re.search(
            pattern,
            source[start:]
        )

        if next_match:

            possible_end = (
                start
                + next_match.start()
            )

            end = min(
                end,
                possible_end
            )

    return source[start:end].strip()


# ============================================================
# EXTRACT SKILLS FROM SECTION
# ============================================================

def extract_section_skills(
    section: str
) -> list[str]:

    if not section:
        return []

    skills = []

    for skill in KNOWN_SKILLS:

        if skill_exists(
            section,
            skill
        ):

            canonical = normalize_skill(
                skill
            )

            if canonical not in [
                normalize_skill(x)
                for x in skills
            ]:

                skills.append(skill)

    return skills


# ============================================================
# DETECT OR GROUPS
# ============================================================

def detect_skill_or_groups(
    text: str
) -> list[list[str]]:
    """Detect known skill alternatives such as FastAPI or Django."""
    if not text:
        return []

    groups = []
    normalized_text = normalize_text(text)

    known = {normalize_skill(skill) for skill in KNOWN_SKILLS}

    # Prefer exact known-skill pairs around the word "or".
    # This avoids capturing words such as "experience with".
    skill_pattern = '|'.join(
        sorted((re.escape(skill) for skill in known if skill), key=len, reverse=True)
    )

    if not skill_pattern:
        return []

    pattern = re.compile(
        rf"(?<![a-z0-9])(?P<left>{skill_pattern})(?![a-z0-9])\s+or\s+(?P<right>{skill_pattern})(?![a-z0-9])",
        re.IGNORECASE
    )

    for match in pattern.finditer(normalized_text):
        left = normalize_skill(match.group("left"))
        right = normalize_skill(match.group("right"))

        group = [left, right]
        if group not in groups:
            groups.append(group)

    return groups


# ============================================================
# PARSE REQUIRED / PREFERRED SKILLS
# ============================================================

def parse_job_sections(
    job_description: str
):
    """Extract Required and Preferred skill sections."""
    if not job_description:
        return "", "", [], []

    required_text = extract_flattened_section(
        job_description,
        "Required Skills",
        ["Preferred Skills", "Education", "Experience"]
    )

    preferred_text = extract_flattened_section(
        job_description,
        "Preferred Skills",
        ["Education", "Experience"]
    )

    if not required_text:
        required_text = extract_section(
            job_description,
            "Required Skills",
            ["Preferred Skills", "Education", "Experience"]
        )

    if not preferred_text:
        preferred_text = extract_section(
            job_description,
            "Preferred Skills",
            ["Education", "Experience"]
        )

    return (
        required_text,
        preferred_text,
        extract_section_skills(required_text),
        extract_section_skills(preferred_text)
    )


# ============================================================
# BUILD OR GROUPS FROM REQUIRED SECTION
# ============================================================

def build_or_groups(
    section: str
) -> list[list[str]]:

    groups = detect_skill_or_groups(
        section
    )

    normalized_groups = []

    for group in groups:

        normalized_group = [
            normalize_skill(skill)
            for skill in group
        ]

        if normalized_group not in normalized_groups:

            normalized_groups.append(
                normalized_group
            )

    return normalized_groups


# ============================================================
# MATCH SKILL
# ============================================================

def direct_skill_match(
    resume_skills: set[str],
    required_skill: str
) -> bool:

    return (
        normalize_skill(required_skill)
        in resume_skills
    )


# ============================================================
# RELATED MATCH
# ============================================================

def find_related_match(
    resume_skills: set[str],
    required_skill: str
):

    required = normalize_skill(
        required_skill
    )

    related = RELATED_SKILLS.get(
        required,
        set()
    )

    for resume_skill in resume_skills:

        if resume_skill in related:

            reason = RELATED_REASONS.get(
                required,
                "This skill is related to the required technology."
            )

            return {
                "required_skill":
                    required_skill,

                "resume_skill":
                    resume_skill,

                "reason":
                    reason
            }

    return None


# ============================================================
# MATCH SKILL GROUP
# ============================================================

def match_skill_group(
    resume_skills: set[str],
    group: list[str]
):

    for skill in group:

        if skill in resume_skills:

            return {
                "matched": True,
                "skill": skill
            }

    return {
        "matched": False,
        "skill": None
    }


# ============================================================
# REMOVE OR-GROUP DUPLICATES
# ============================================================

def remove_or_group_duplicates(
    skills: list[str],
    or_groups: list[list[str]]
) -> list[str]:

    result = []

    grouped_skills = set()

    for group in or_groups:

        for skill in group:
            grouped_skills.add(skill)

    for skill in skills:

        normalized = normalize_skill(
            skill
        )

        if normalized not in grouped_skills:

            result.append(skill)

    return result


# ============================================================
# SCORE
# ============================================================

def calculate_scores(
    required_total: int,
    required_matched: int,
    preferred_total: int,
    preferred_matched: int
):

    if required_total > 0:

        required_score = round(
            (
                required_matched
                / required_total
            ) * 100
        )

    else:

        required_score = 0

    if preferred_total > 0:

        preferred_score = round(
            (
                preferred_matched
                / preferred_total
            ) * 100
        )

    else:

        preferred_score = 0

    # Required skills are more important.
    #
    # 80% Required
    # 20% Preferred

    final_score = round(
        (
            required_score * 0.80
        )
        +
        (
            preferred_score * 0.20
        )
    )

    return (
        required_score,
        preferred_score,
        final_score
    )


# ============================================================
# MATCH JOB DESCRIPTION
# ============================================================

def match_job_description(
    resume_skills: list[str],
    job_description: str
):

    if not job_description:
        raise ValueError(
            "Job description cannot be empty."
        )

    if not resume_skills:
        resume_skills = []

    # --------------------------------------------------------
    # Normalize resume skills
    # --------------------------------------------------------

    normalized_resume_skills = {
        normalize_skill(skill)
        for skill in resume_skills
        if skill
    }

    # --------------------------------------------------------
    # Parse JD
    # --------------------------------------------------------

    (
        required_text,
        preferred_text,
        required_skills,
        preferred_skills
    ) = parse_job_sections(
        job_description
    )

    # --------------------------------------------------------
    # Fallback
    # --------------------------------------------------------

    if not required_text:

        required_text = normalize_text(
            job_description
        )

    # --------------------------------------------------------
    # Detect OR groups
    # --------------------------------------------------------

    required_or_groups = build_or_groups(
        required_text
    )

    preferred_or_groups = build_or_groups(
        preferred_text
    )

    # --------------------------------------------------------
    # Required direct matches
    # --------------------------------------------------------

    matched_required = []
    missing_required = []

    # Skills that belong to OR groups
    grouped_required = set()

    for group in required_or_groups:

        for skill in group:
            grouped_required.add(skill)

    # Normal required skills
    normal_required_skills = []

    for skill in required_skills:

        normalized = normalize_skill(
            skill
        )

        if normalized not in grouped_required:

            normal_required_skills.append(
                normalized
            )

    # Direct matching
    for skill in normal_required_skills:

        if skill in normalized_resume_skills:

            matched_required.append(
                skill
            )

        else:

            missing_required.append(
                skill
            )

    # --------------------------------------------------------
    # OR GROUP matching
    # --------------------------------------------------------

    for group in required_or_groups:

        matched = False
        matched_skill = None

        for skill in group:

            if skill in normalized_resume_skills:

                matched = True
                matched_skill = skill
                break

        if matched:

            matched_required.append(
                matched_skill
            )

        else:

            # Represent OR group as one requirement.
            missing_required.append(
                " or ".join(
                    skill.upper()
                    if skill == "ci/cd"
                    else skill.title()
                    for skill in group
                )
            )

    # --------------------------------------------------------
    # Preferred
    # --------------------------------------------------------

    grouped_preferred = set()

    for group in preferred_or_groups:

        for skill in group:
            grouped_preferred.add(skill)

    normal_preferred_skills = []

    for skill in preferred_skills:

        normalized = normalize_skill(
            skill
        )

        if normalized not in grouped_preferred:

            normal_preferred_skills.append(
                normalized
            )

    matched_preferred = []
    missing_preferred = []

    for skill in normal_preferred_skills:

        if skill in normalized_resume_skills:

            matched_preferred.append(
                skill
            )

        else:

            missing_preferred.append(
                skill
            )

    # --------------------------------------------------------
    # Preferred OR groups
    # --------------------------------------------------------

    for group in preferred_or_groups:

        matched = False

        for skill in group:

            if skill in normalized_resume_skills:

                matched = True
                matched_preferred.append(
                    skill
                )
                break

        if not matched:

            missing_preferred.append(
                " or ".join(
                    skill.title()
                    for skill in group
                )
            )

    # --------------------------------------------------------
    # Remove duplicate skills
    # --------------------------------------------------------

    matched_required = list(
        dict.fromkeys(
            matched_required
        )
    )

    missing_required = list(
        dict.fromkeys(
            missing_required
        )
    )

    matched_preferred = list(
        dict.fromkeys(
            matched_preferred
        )
    )

    missing_preferred = list(
        dict.fromkeys(
            missing_preferred
        )
    )

    # --------------------------------------------------------
    # Counts
    # --------------------------------------------------------

    required_total = (
        len(matched_required)
        +
        len(missing_required)
    )

    preferred_total = (
        len(matched_preferred)
        +
        len(missing_preferred)
    )

    required_matched_count = len(
        matched_required
    )

    preferred_matched_count = len(
        matched_preferred
    )

    # --------------------------------------------------------
    # Scores
    # --------------------------------------------------------

    (
        required_score,
        preferred_score,
        final_score
    ) = calculate_scores(
        required_total,
        required_matched_count,
        preferred_total,
        preferred_matched_count
    )

    # --------------------------------------------------------
    # Related matches
    # --------------------------------------------------------

    related_matches = []

    all_missing = (
        missing_required
        +
        missing_preferred
    )

    for missing_skill in all_missing:

        # Skip OR-group descriptions.
        if " or " in missing_skill.lower():
            continue

        related = find_related_match(
            normalized_resume_skills,
            missing_skill
        )

        if related:

            related_matches.append(
                related
            )

    # Remove duplicate related matches.
    unique_related = []

    seen_related = set()

    for item in related_matches:

        key = (
            normalize_skill(
                item["required_skill"]
            ),
            normalize_skill(
                item["resume_skill"]
            )
        )

        if key not in seen_related:

            seen_related.add(key)

            unique_related.append(
                item
            )

    # --------------------------------------------------------
    # Recommendations
    # --------------------------------------------------------

    recommendations = []

    for skill in missing_required:

        recommendations.append(
            f"High Priority: Improve {skill}."
        )

    for skill in missing_preferred:

        recommendations.append(
            f"Medium Priority: Consider learning {skill}."
        )

    if not recommendations:

        recommendations.append(
            "Excellent! Your resume covers "
            "the major skills required for this job."
        )

    # --------------------------------------------------------
    # Match level
    # --------------------------------------------------------

    if final_score >= 80:

        match_level = "Excellent Match"

    elif final_score >= 60:

        match_level = "Good Match"

    elif final_score >= 40:

        match_level = "Moderate Match"

    else:

        match_level = "Low Match"

    # --------------------------------------------------------
    # Console output
    # --------------------------------------------------------

    print()
    print(
        "================ JOB MATCH ================"
    )

    print()
    print("Required Skills:")

    grouped_required_display = set()

    for group in required_or_groups:
        grouped_required_display.update(group)
        print(
            "  - " + " or ".join(
                skill.upper() if skill == "ci/cd" else skill.title()
                for skill in group
            )
        )

    for skill in required_skills:
        if normalize_skill(skill) in grouped_required_display:
            continue
        print(f"  - {skill}")

    print()
    print("Preferred Skills:")

    grouped_preferred_display = set()

    for group in preferred_or_groups:
        grouped_preferred_display.update(group)
        print(
            "  - " + " or ".join(
                skill.upper() if skill == "ci/cd" else skill.title()
                for skill in group
            )
        )

    for skill in preferred_skills:
        if normalize_skill(skill) in grouped_preferred_display:
            continue
        print(f"  - {skill}")

    print()
    print("Matched Required:")

    for skill in matched_required:

        print(
            f"  ✓ {skill}"
        )

    print()
    print("Missing Required:")

    for skill in missing_required:

        print(
            f"  ✕ {skill}"
        )

    print()
    print("Matched Preferred:")

    for skill in matched_preferred:

        print(
            f"  ✓ {skill}"
        )

    print()
    print("Missing Preferred:")

    for skill in missing_preferred:

        print(
            f"  ✕ {skill}"
        )

    print()
    print(
        "Required Score:"
    )

    print(
        f"   {required_score}"
    )

    print()
    print(
        "Preferred Score:"
    )

    print(
        f"   {preferred_score}"
    )

    print()
    print(
        "Final Score:"
    )

    print(
        f"   {final_score}"
    )

    print()

    if unique_related:

        print(
            "Related Matches:"
        )

        for item in unique_related:

            print(
                f"  → "
                f"{item['required_skill']} "
                f"<- "
                f"{item['resume_skill']}"
            )

            print(
                f"     {item['reason']}"
            )

    print(
        "============================================"
    )

    print()

    # --------------------------------------------------------
    # Final API response
    # --------------------------------------------------------

    return {

        "match_score":
            final_score,

        "match_level":
            match_level,

        "required_score":
            required_score,

        "preferred_score":
            preferred_score,

        "required_skills":
            required_skills,

        "preferred_skills":
            preferred_skills,

        "matched_required":
            matched_required,

        "missing_required":
            missing_required,

        "matched_preferred":
            matched_preferred,

        "missing_preferred":
            missing_preferred,

        "required_total":
            required_total,

        "required_matched":
            required_matched_count,

        "preferred_total":
            preferred_total,

        "preferred_matched":
            preferred_matched_count,

        "related_matches":
            unique_related,

        "recommendations":
            recommendations,

        "skill_gaps":
            [
                {
                    "skill": skill,
                    "priority": "High",
                    "reason":
                        "This skill is required by the job description."
                }
                for skill in missing_required
            ]
            +
            [
                {
                    "skill": skill,
                    "priority": "Medium",
                    "reason":
                        "This skill is preferred by the job description."
                }
                for skill in missing_preferred
            ]
    }