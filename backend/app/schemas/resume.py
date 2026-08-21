from pydantic import BaseModel


class ResumeResponse(BaseModel):

    id: int

    filename: str

    filepath: str

    filetype: str | None = None

    filesize: int | None = None

    parsed_text: str | None = None

    skills: str | None = None

    education: str | None = None

    experience: str | None = None

    projects: str | None = None

    certifications: str | None = None

    class Config:
        from_attributes = True