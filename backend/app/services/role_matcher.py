# backend/app/services/role_matcher.py

"""
Role-specific resume matching engine for PrepAI.

Compares the skills extracted from a user's resume
against the skills expected for a target job role.

Also provides:
- Skill gap analysis
- Skill priority
- Learning roadmap
- Recommended project
"""


# ============================================================
# ROLE REQUIREMENTS
# ============================================================

ROLE_REQUIREMENTS = {

    "Python Backend Developer": {
        "skills": [
            "Python",
            "FastAPI",
            "Django",
            "Flask",
            "SQL",
            "MySQL",
            "PostgreSQL",
            "REST API",
            "Docker",
            "Git",
            "GitHub",
            "AWS"
        ]
    },

    "Machine Learning Engineer": {
        "skills": [
            "Python",
            "NumPy",
            "Pandas",
            "Scikit-learn",
            "PyTorch",
            "TensorFlow",
            "Machine Learning",
            "Deep Learning",
            "SQL",
            "Git",
            "GitHub"
        ]
    },

    "Full Stack Developer": {
        "skills": [
            "HTML",
            "CSS",
            "JavaScript",
            "React",
            "Node.js",
            "Python",
            "Java",
            "SQL",
            "MySQL",
            "REST API",
            "Git",
            "GitHub",
            "Docker"
        ]
    },

    "Data Analyst": {
        "skills": [
            "Python",
            "SQL",
            "Excel",
            "Pandas",
            "NumPy",
            "Matplotlib",
            "Seaborn",
            "Power BI",
            "Tableau",
            "Statistics",
            "Git"
        ]
    },

    "Frontend Developer": {
        "skills": [
            "HTML",
            "CSS",
            "JavaScript",
            "TypeScript",
            "React",
            "Angular",
            "Vue",
            "Git",
            "GitHub",
            "REST API"
        ]
    },

    "DevOps Engineer": {
        "skills": [
            "Linux",
            "Git",
            "GitHub",
            "Docker",
            "Kubernetes",
            "Jenkins",
            "CI/CD",
            "AWS",
            "Azure",
            "Terraform",
            "Python",
            "Bash"
        ]
    }
}


# ============================================================
# SKILL ALIASES
# ============================================================

SKILL_ALIASES = {

    "scikit learn": "scikit-learn",
    "sklearn": "scikit-learn",

    "node": "node.js",
    "nodejs": "node.js",

    "javascript": "javascript",
    "js": "javascript",

    "typescript": "typescript",
    "ts": "typescript",

    "postgres": "postgresql",

    "rest": "rest api",
    "restful": "rest api",
    "restful api": "rest api",

    "ml": "machine learning",
    "dl": "deep learning",

    "powerbi": "power bi",

    "ci cd": "ci/cd",

    "github": "github"
}


# ============================================================
# SKILL PRIORITIES
# ============================================================

SKILL_PRIORITIES = {

    # --------------------------------------------------------
    # Python Backend Developer
    # --------------------------------------------------------

    "Python Backend Developer": {

        "Python": "High",
        "FastAPI": "High",
        "Django": "High",
        "Flask": "Medium",
        "SQL": "High",
        "MySQL": "High",
        "PostgreSQL": "High",
        "REST API": "High",
        "Docker": "High",
        "Git": "Medium",
        "GitHub": "Medium",
        "AWS": "Medium"
    },


    # --------------------------------------------------------
    # Machine Learning Engineer
    # --------------------------------------------------------

    "Machine Learning Engineer": {

        "Python": "High",
        "NumPy": "High",
        "Pandas": "High",
        "Scikit-learn": "High",
        "PyTorch": "High",
        "TensorFlow": "Medium",
        "Machine Learning": "High",
        "Deep Learning": "High",
        "SQL": "Medium",
        "Git": "Medium",
        "GitHub": "Medium"
    },


    # --------------------------------------------------------
    # Full Stack Developer
    # --------------------------------------------------------

    "Full Stack Developer": {

        "HTML": "High",
        "CSS": "High",
        "JavaScript": "High",
        "React": "High",
        "Node.js": "High",
        "Python": "Medium",
        "Java": "Medium",
        "SQL": "High",
        "MySQL": "Medium",
        "REST API": "High",
        "Git": "Medium",
        "GitHub": "Medium",
        "Docker": "High"
    },


    # --------------------------------------------------------
    # Data Analyst
    # --------------------------------------------------------

    "Data Analyst": {

        "Python": "High",
        "SQL": "High",
        "Excel": "High",
        "Pandas": "High",
        "NumPy": "Medium",
        "Matplotlib": "Medium",
        "Seaborn": "Medium",
        "Power BI": "High",
        "Tableau": "High",
        "Statistics": "High",
        "Git": "Low"
    },


    # --------------------------------------------------------
    # Frontend Developer
    # --------------------------------------------------------

    "Frontend Developer": {

        "HTML": "High",
        "CSS": "High",
        "JavaScript": "High",
        "TypeScript": "Medium",
        "React": "High",
        "Angular": "Medium",
        "Vue": "Medium",
        "Git": "Medium",
        "GitHub": "Medium",
        "REST API": "High"
    },


    # --------------------------------------------------------
    # DevOps Engineer
    # --------------------------------------------------------

    "DevOps Engineer": {

        "Linux": "High",
        "Git": "Medium",
        "GitHub": "Medium",
        "Docker": "High",
        "Kubernetes": "High",
        "Jenkins": "High",
        "CI/CD": "High",
        "AWS": "High",
        "Azure": "Medium",
        "Terraform": "High",
        "Python": "Medium",
        "Bash": "High"
    }
}


# ============================================================
# SKILL REASONS
# ============================================================

SKILL_REASONS = {

    "SQL":
        "Essential for querying and managing relational databases.",

    "REST API":
        "Core requirement for backend API development and integration.",

    "FastAPI":
        "A modern Python framework widely used for building high-performance APIs.",

    "Django":
        "A major Python web framework used for scalable backend applications.",

    "Flask":
        "A lightweight Python framework useful for backend and API development.",

    "PostgreSQL":
        "A widely used production-grade relational database.",

    "MySQL":
        "Commonly used for relational database development.",

    "Docker":
        "Important for containerizing applications and creating consistent deployments.",

    "AWS":
        "Cloud knowledge is valuable for deploying and operating backend applications.",

    "Git":
        "Essential for source-code management and collaborative development.",

    "GitHub":
        "Important for collaboration, version control and demonstrating projects.",

    "Python":
        "Core programming language for this career role.",

    "JavaScript":
        "Core language for modern web application development.",

    "React":
        "Popular frontend framework/library used to build modern interfaces.",

    "Node.js":
        "Common backend JavaScript runtime for full-stack applications.",

    "HTML":
        "Fundamental technology for building web page structure.",

    "CSS":
        "Essential for styling and responsive web interfaces.",

    "Machine Learning":
        "Core knowledge required for developing predictive machine learning systems.",

    "Deep Learning":
        "Important for advanced machine learning and neural network applications.",

    "Pandas":
        "Widely used for data manipulation and analysis.",

    "NumPy":
        "Fundamental Python library for numerical computing.",

    "Scikit-learn":
        "Important machine learning library for classical ML algorithms.",

    "PyTorch":
        "Popular deep learning framework used for model development.",

    "TensorFlow":
        "Widely used framework for machine learning and deep learning.",

    "Linux":
        "Core operating system knowledge for infrastructure and DevOps work.",

    "Kubernetes":
        "Important for managing containerized applications at scale.",

    "Jenkins":
        "Common CI/CD automation tool.",

    "CI/CD":
        "Core DevOps practice for automated software delivery.",

    "Terraform":
        "Infrastructure-as-code knowledge used to automate cloud infrastructure.",

    "Bash":
        "Important scripting skill for Linux and DevOps automation."
}


# ============================================================
# RECOMMENDED PROJECTS
# ============================================================

RECOMMENDED_PROJECTS = {

    "Python Backend Developer":
        "Build a production-ready FastAPI REST API with PostgreSQL, JWT authentication and Docker.",

    "Machine Learning Engineer":
        "Build an end-to-end machine learning prediction system using Python, Pandas, Scikit-learn and FastAPI.",

    "Full Stack Developer":
        "Build a full-stack web application using React, Node.js or Python, MySQL and REST APIs.",

    "Data Analyst":
        "Build an interactive sales analytics dashboard using Python, Pandas, SQL and Power BI.",

    "Frontend Developer":
        "Build a responsive React dashboard consuming data from a REST API.",

    "DevOps Engineer":
        "Build a CI/CD deployment pipeline using GitHub, Docker, Jenkins and AWS."
}


# ============================================================
# NORMALIZE SKILL
# ============================================================

def normalize_skill(skill: str) -> str:
    """
    Normalize skill names so that matching is
    case-insensitive and alias-aware.
    """

    if not skill:
        return ""

    normalized = skill.strip().lower()

    normalized = " ".join(
        normalized.split()
    )

    normalized = normalized.replace(
        "-", " "
    )

    normalized = " ".join(
        normalized.split()
    )

    return SKILL_ALIASES.get(
        normalized,
        normalized
    )


# ============================================================
# GET SKILL PRIORITY
# ============================================================

def get_skill_priority(
    target_role: str,
    skill: str
) -> str:

    role_priorities = SKILL_PRIORITIES.get(
        target_role,
        {}
    )

    return role_priorities.get(
        skill,
        "Medium"
    )


# ============================================================
# GET SKILL REASON
# ============================================================

def get_skill_reason(
    skill: str
) -> str:

    return SKILL_REASONS.get(
        skill,
        f"{skill} is an important skill for this target role."
    )


# ============================================================
# BUILD SKILL GAPS
# ============================================================

def build_skill_gaps(
    target_role: str,
    missing_skills: list[str]
):

    skill_gaps = []

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    for skill in missing_skills:

        priority = get_skill_priority(
            target_role,
            skill
        )

        skill_gaps.append({

            "skill": skill,

            "priority": priority,

            "reason": get_skill_reason(
                skill
            )
        })

    # High → Medium → Low

    skill_gaps.sort(
        key=lambda item:
            priority_order[
                item["priority"]
            ]
    )

    return skill_gaps


# ============================================================
# BUILD LEARNING ROADMAP
# ============================================================

def build_learning_roadmap(
    skill_gaps: list[dict]
):

    roadmap = []

    for gap in skill_gaps:

        roadmap.append(
            gap["skill"]
        )

    return roadmap


# ============================================================
# MATCH ROLE
# ============================================================

def match_role(
    resume_skills: list[str],
    target_role: str
):
    """
    Compare resume skills against the requirements
    of a selected job role.

    Returns:
    - Match score
    - Match level
    - Matched skills
    - Missing skills
    - Skill gaps
    - Learning roadmap
    - Recommended project
    """

    # --------------------------------------------------------
    # Validate target role
    # --------------------------------------------------------

    if target_role not in ROLE_REQUIREMENTS:

        raise ValueError(
            f"Unsupported target role: {target_role}"
        )


    # --------------------------------------------------------
    # Get required skills
    # --------------------------------------------------------

    required_skills = ROLE_REQUIREMENTS[
        target_role
    ]["skills"]


    # --------------------------------------------------------
    # Normalize resume skills
    # --------------------------------------------------------

    normalized_resume_skills = {

        normalize_skill(skill)

        for skill in resume_skills

        if skill and skill.strip()
    }


    # --------------------------------------------------------
    # Find matched and missing skills
    # --------------------------------------------------------

    matched_skills = []
    missing_skills = []


    for required_skill in required_skills:

        normalized_required = normalize_skill(
            required_skill
        )

        if normalized_required in normalized_resume_skills:

            matched_skills.append(
                required_skill
            )

        else:

            missing_skills.append(
                required_skill
            )


    # --------------------------------------------------------
    # Calculate match percentage
    # --------------------------------------------------------

    total_required = len(
        required_skills
    )

    matched_count = len(
        matched_skills
    )

    missing_count = len(
        missing_skills
    )


    if total_required > 0:

        match_score = round(
            (
                matched_count
                / total_required
            ) * 100
        )

    else:

        match_score = 0


    # --------------------------------------------------------
    # Match level
    # --------------------------------------------------------

    if match_score >= 80:

        match_level = "Excellent Match"

    elif match_score >= 60:

        match_level = "Good Match"

    elif match_score >= 40:

        match_level = "Moderate Match"

    else:

        match_level = "Low Match"


    # --------------------------------------------------------
    # Skill Gap Intelligence
    # --------------------------------------------------------

    skill_gaps = build_skill_gaps(
        target_role,
        missing_skills
    )


    # --------------------------------------------------------
    # Learning Roadmap
    # --------------------------------------------------------

    learning_roadmap = build_learning_roadmap(
        skill_gaps
    )


    # --------------------------------------------------------
    # Recommendations
    # --------------------------------------------------------

    recommendations = []


    for gap in skill_gaps:

        recommendations.append(

            f"{gap['priority']} Priority: "
            f"Learn {gap['skill']} — "
            f"{gap['reason']}"
        )


    if not recommendations:

        recommendations.append(
            "Excellent! Your resume covers all "
            "the major skills for this role."
        )


    # --------------------------------------------------------
    # Recommended Project
    # --------------------------------------------------------

    recommended_project = (
        RECOMMENDED_PROJECTS.get(
            target_role,
            "Build a practical project that demonstrates "
            "the missing skills for this role."
        )
    )


    # --------------------------------------------------------
    # Final result
    # --------------------------------------------------------

    return {

        "target_role":
            target_role,

        "match_score":
            match_score,

        "match_level":
            match_level,

        "total_required_skills":
            total_required,

        "matched_count":
            matched_count,

        "missing_count":
            missing_count,

        "matched_skills":
            matched_skills,

        "missing_skills":
            missing_skills,

        "recommendations":
            recommendations,

        "skill_gaps":
            skill_gaps,

        "learning_roadmap":
            learning_roadmap,

        "recommended_project":
            recommended_project
    }