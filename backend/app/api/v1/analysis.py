from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Body
)
from sqlalchemy.orm import Session
import re

from app.database.database import get_db
from app.api.dependencies import get_current_user

from app.models.user import User
from app.models.resume import Resume

from app.schemas.analysis import ResumeAnalysisResponse

from app.services.ats_scorer import calculate_ats_score
from app.services.job_recommender import recommend_jobs
from app.services.resume_improver import improve_resume
from app.services.jd_matcher import match_job_description
from app.services.role_matcher import match_role


router = APIRouter(
    prefix="/analysis",
    tags=["Resume Analysis"]
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def clean_text(value):
    """
    Clean extracted resume/JD text.
    """

    if not value:
        return ""

    value = str(value)

    value = re.sub(
        r"\s+",
        " ",
        value
    )

    return value.strip()


def parse_list(value):
    """
    Safely convert comma/newline/semicolon separated
    values into a clean list.
    """

    if not value:
        return []

    value = str(value).strip()

    if "\n" in value:

        items = re.split(
            r"\n+",
            value
        )

    else:

        items = re.split(
            r"[;,]+",
            value
        )

    return [
        clean_text(item)
        for item in items
        if clean_text(item)
    ]


def parse_projects(value):
    """
    Parse projects without blindly splitting commas.
    """

    if not value:
        return []

    value = str(value).strip()

    lines = [
        clean_text(line)
        for line in re.split(
            r"\n+",
            value
        )
        if clean_text(line)
    ]

    if len(lines) > 1:
        return lines

    separators = re.split(
        r"\s*(?:\|\|\||;;;|\n{2,})\s*",
        value
    )

    if len(separators) > 1:

        return [
            clean_text(project)
            for project in separators
            if clean_text(project)
        ]

    return [
        clean_text(value)
    ]


def normalize_projects(projects):
    """
    Remove duplicate projects while preserving order.
    """

    seen = set()

    result = []

    for project in projects:

        project = clean_text(project)

        if not project:
            continue

        key = project.lower()

        if key not in seen:

            seen.add(key)

            result.append(
                project
            )

    return result


# ============================================================
# RESUME SKILLS
# ============================================================

def get_resume_skills(resume: Resume) -> list[str]:
    """
    Get the user's resume skills using one consistent
    normalization path.

    This function is intentionally shared by:
        /match-job
        /match-role
        resume analysis
    """

    if resume is None:
        return []

    skills = parse_list(
        resume.skills
    )

    # --------------------------------------------------------
    # Remove duplicates case-insensitively
    # --------------------------------------------------------

    seen = set()

    normalized_skills = []

    for skill in skills:

        skill = clean_text(skill)

        if not skill:
            continue

        key = skill.lower()

        if key in seen:
            continue

        seen.add(key)

        normalized_skills.append(
            skill
        )

    return normalized_skills


# ============================================================
# RESUME ANALYSIS
# ============================================================

@router.get(
    "/",
    response_model=ResumeAnalysisResponse
)
def analyze_resume(
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(
        get_db
    )
):

    # --------------------------------------------------------
    # Get Resume
    # --------------------------------------------------------

    resume = (
        db.query(Resume)
        .filter(
            Resume.user_id == current_user.id
        )
        .first()
    )

    if resume is None:

        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    # --------------------------------------------------------
    # Skills
    # --------------------------------------------------------

    skills = get_resume_skills(
        resume
    )
    print("\n========== RAW RESUME SKILLS ==========")
    print(resume.skills)
    print("=======================================\n")

    # --------------------------------------------------------
    # Education
    # --------------------------------------------------------

    education = parse_list(
        resume.education
    )

    # --------------------------------------------------------
    # Experience
    # --------------------------------------------------------

    experience = parse_list(
        resume.experience
    )

    # --------------------------------------------------------
    # Projects
    # --------------------------------------------------------

    projects = []

    if resume.projects:

        projects = [
            project.strip()
            for project in resume.projects.split(
                "|||"
            )
            if project.strip()
        ]

    projects = normalize_projects(
        projects
    )

    # --------------------------------------------------------
    # Certifications
    # --------------------------------------------------------

    certifications = parse_list(
        resume.certifications
    )

    # --------------------------------------------------------
    # Remove duplicates
    # --------------------------------------------------------

    education = list(
        dict.fromkeys(
            education
        )
    )

    experience = list(
        dict.fromkeys(
            experience
        )
    )

    certifications = list(
        dict.fromkeys(
            certifications
        )
    )

    # --------------------------------------------------------
    # ATS SCORE
    # --------------------------------------------------------

    ats_score, feedback, score_breakdown = (
        calculate_ats_score(
            skills,
            education,
            experience,
            projects,
            certifications
        )
    )

    print(
        "\n========== ATS DEBUG =========="
    )

    print(
        "Skills:",
        len(skills)
    )

    print(
        "Education:",
        len(education)
    )

    print(
        "Experience:",
        len(experience)
    )

    print(
        "Projects:",
        len(projects)
    )

    print(
        "Certifications:",
        len(certifications)
    )

    print(
        "ATS Score:",
        ats_score
    )

    print(
        "===============================\n"
    )

    # --------------------------------------------------------
    # JOB RECOMMENDATIONS
    # --------------------------------------------------------

    recommended_jobs = recommend_jobs(
        skills
    )

    # --------------------------------------------------------
    # RESUME IMPROVEMENTS
    # --------------------------------------------------------

    improvements = improve_resume(
        skills,
        education,
        experience,
        projects,
        certifications
    )

    # --------------------------------------------------------
    # DEBUG
    # --------------------------------------------------------

    print(
        "\n================ RESUME ANALYSIS ================"
    )

    print(
        "Skills:"
    )

    for skill in skills:

        print(
            "  -",
            skill
        )

    print(
        "\nEducation:"
    )

    for item in education:

        print(
            "  -",
            item
        )

    print(
        "\nExperience:"
    )

    for item in experience:

        print(
            "  -",
            item
        )

    print(
        "\nProjects:"
    )

    for project in projects:

        print(
            "  -",
            project
        )

    print(
        "\nCertifications:"
    )

    for cert in certifications:

        print(
            "  -",
            cert
        )

    print(
        "\nRecommended Jobs:"
    )

    for job in recommended_jobs:

        print(
            "  -",
            job
        )

    print(
        "\nImprovements:"
    )

    for improvement in improvements:

        print(
            "  -",
            improvement
        )

    print(
        "=================================================\n"
    )

    # --------------------------------------------------------
    # RESPONSE
    # --------------------------------------------------------

    return ResumeAnalysisResponse(

        skills=skills,

        education=education,

        experience=experience,

        projects=projects,

        certifications=certifications,

        total_skills=len(
            skills
        ),

        total_education=len(
            education
        ),

        total_experience=len(
            experience
        ),

        ats_score=ats_score,

        score_breakdown=score_breakdown,

        feedback=feedback,

        recommended_jobs=recommended_jobs,

        improvements=improvements
    )


# ============================================================
# JOB DESCRIPTION MATCHING
# ============================================================

@router.post(
    "/match-job"
)
def match_job(
    job_description: str,
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(
        get_db
    )
):

    # --------------------------------------------------------
    # Get Resume
    # --------------------------------------------------------

    resume = (
        db.query(Resume)
        .filter(
            Resume.user_id == current_user.id
        )
        .first()
    )

    if resume is None:

        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    # --------------------------------------------------------
    # Get Resume Skills
    # --------------------------------------------------------

    resume_skills = get_resume_skills(
        resume
    )

    # --------------------------------------------------------
    # Validate Resume Skills
    # --------------------------------------------------------

    if not resume_skills:

        raise HTTPException(
            status_code=400,
            detail="No resume skills found. Please upload or update your resume first."
        )

    # --------------------------------------------------------
    # Validate Job Description
    # --------------------------------------------------------

    job_description = clean_text(
        job_description
    )

    if not job_description:

        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    # --------------------------------------------------------
    # DEBUG
    # --------------------------------------------------------

    print(
        "\n================ JOB MATCH INPUT ================"
    )

    print(
        "Resume Skills:"
    )

    for skill in resume_skills:

        print(
            "  -",
            skill
        )

    print(
        "\nJob Description Length:",
        len(job_description)
    )

    print(
        "=================================================\n"
    )

    # --------------------------------------------------------
    # Match
    # --------------------------------------------------------

    try:

        result = match_job_description(
            resume_skills,
            job_description
        )

    except Exception as error:

        print(
            "\nJOB MATCH ERROR:",
            repr(error)
        )

        raise HTTPException(
            status_code=500,
            detail=f"Job matching failed: {str(error)}"
        )

    # --------------------------------------------------------
    # Return Result
    # --------------------------------------------------------

    return result


# ============================================================
# ROLE-SPECIFIC RESUME MATCHING
# ============================================================

@router.post(
    "/match-role"
)
def match_resume_to_role(
    target_role: str = Body(
        ...,
        embed=True
    ),
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(
        get_db
    )
):

    # --------------------------------------------------------
    # Get Resume
    # --------------------------------------------------------

    resume = (
        db.query(Resume)
        .filter(
            Resume.user_id == current_user.id
        )
        .first()
    )

    if resume is None:

        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    # --------------------------------------------------------
    # Validate Target Role
    # --------------------------------------------------------

    target_role = target_role.strip()

    if not target_role:

        raise HTTPException(
            status_code=400,
            detail="Target role cannot be empty."
        )

    # --------------------------------------------------------
    # Get Resume Skills
    # --------------------------------------------------------

    resume_skills = get_resume_skills(
        resume
    )

    if not resume_skills:

        raise HTTPException(
            status_code=400,
            detail="No resume skills found. Please upload or update your resume first."
        )

    # --------------------------------------------------------
    # Match
    # --------------------------------------------------------

    try:

        result = match_role(
            resume_skills,
            target_role
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    # --------------------------------------------------------
    # Debug
    # --------------------------------------------------------

    print(
        "\n================ ROLE MATCH ================"
    )

    print(
        "Target Role:"
    )

    print(
        "  -",
        target_role
    )

    print(
        "\nResume Skills:"
    )

    for skill in resume_skills:

        print(
            "  -",
            skill
        )

    print(
        "\nMatched Skills:"
    )

    for skill in result[
        "matched_skills"
    ]:

        print(
            "  ✓",
            skill
        )

    print(
        "\nMissing Skills:"
    )

    for skill in result[
        "missing_skills"
    ]:

        print(
            "  ✕",
            skill
        )

    print(
        "\nMatch Score:"
    )

    print(
        "  ",
        result[
            "match_score"
        ]
    )

    print(
        "============================================\n"
    )

    return result