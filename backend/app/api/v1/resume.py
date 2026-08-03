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

    existing = db.query(Resume).filter(
        Resume.user_id == current_user.id
    ).first()

    if existing:

        existing.filename = filename
        existing.filepath = filepath
        existing.filetype = extension
        existing.filesize = len(content)

        db.commit()
        db.refresh(existing)

        return existing

    resume = Resume(
        user_id=current_user.id,
        filename=filename,
        filepath=filepath,
        filetype=extension,
        filesize=len(content)
    )

    db.add(resume)
    db.commit()
    db.refresh(resume)

    return resume