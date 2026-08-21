import os
import shutil

from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    HTTPException
)

from sqlalchemy.orm import Session

from app.database.database import get_db
from app.api.dependencies import get_current_user

from app.services.resume_parser import parse_resume
from app.services.text_cleaner import clean_resume_text

from app.services.skill_extractor import extract_skills
from app.services.education_extractor import extract_education
from app.services.experience_extractor import extract_experience
from app.services.section_detector import detect_sections
from app.services.project_extractor import extract_projects
from app.services.certification_extractor import extract_certifications

from app.models.user import User
from app.models.resume import Resume

from app.schemas.resume import ResumeResponse

router = APIRouter(
    prefix="/resume",
    tags=["Resume"]
)

UPLOAD_FOLDER = "uploads/resumes"

ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx"
}

MAX_FILE_SIZE = 10 * 1024 * 1024


@router.post(
    "/upload",
    response_model=ResumeResponse
)
def upload_resume(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    extension = os.path.splitext(
        file.filename
    )[1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are allowed."
        )

    content = file.file.read()

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="Maximum file size is 10 MB."
        )

    file.file.seek(0)

    os.makedirs(
        UPLOAD_FOLDER,
        exist_ok=True
    )

    filename = f"user_{current_user.id}{extension}"

    filepath = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )
    parsed_text = parse_resume(filepath)

    parsed_text = clean_resume_text(parsed_text)

    sections = detect_sections(parsed_text)

    print("Sections found:")
    for key, value in sections.items():
        print(f"{key}: {len(value)} lines")

    skills = extract_skills(
    "\n".join(sections["skills"])
    )

    education = extract_education(
    "\n".join(sections["education"])
    )

    experience = extract_experience(
    "\n".join(sections["experience"])
    )

    projects = extract_projects(
    "\n".join(sections["projects"])
    )
    
    certifications = extract_certifications(
    "\n".join(sections["certifications"])
    )

    from app.services.contact_extractor import extract_contact

    contact = extract_contact(parsed_text)

    print("Skills:", skills)
    print("Education:", education)
    print("Experience:", experience)
    print("Projects:", projects)
    print("Certifications:", certifications)

     
    skills_text = ", ".join(skills)

    education_text = ", ".join(education)

    experience_text = ", ".join(experience)

    projects_text = "|||".join(projects)

    certifications_text = ", ".join(certifications)
    
    existing = db.query(Resume).filter(
        Resume.user_id == current_user.id
    ).first()

    if existing:

        existing.filename = filename
        existing.filepath = filepath
        existing.filetype = extension
        existing.filesize = len(content)
        existing.parsed_text = parsed_text
        existing.skills = skills_text
        existing.education = education_text
        existing.experience = experience_text
        existing.projects = projects_text
        existing.certifications = certifications_text

        print(type(existing.projects))
        print(existing.projects)

        db.commit()
        db.refresh(existing)

        return existing
    
    print("Resume class:", Resume)
    print("Resume module:", Resume.__module__)
    print("Columns:", list(Resume.__table__.columns.keys()))

    resume = Resume(
        user_id=current_user.id,
        filename=filename,
        filepath=filepath,
        filetype=extension,
        filesize=len(content),

        parsed_text=parsed_text,

        skills=skills_text,
        
        education=education_text,

        experience=experience_text,

        projects=projects_text,

        certifications=certifications_text
    )

    db.add(resume)
    db.commit()
    db.refresh(resume)

    return resume
