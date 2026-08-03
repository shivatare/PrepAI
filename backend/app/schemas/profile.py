from pydantic import BaseModel
from typing import Optional


class ProfileBase(BaseModel):

    phone: Optional[str] = None

    college: Optional[str] = None

    degree: Optional[str] = None

    branch: Optional[str] = None

    graduation_year: Optional[int] = None

    skills: Optional[str] = None

    experience: Optional[str] = None

    bio: Optional[str] = None

    linkedin: Optional[str] = None

    github: Optional[str] = None

    portfolio: Optional[str] = None


class ProfileCreate(ProfileBase):
    pass


class ProfileUpdate(ProfileBase):
    pass


class ProfileResponse(ProfileBase):

    id: int

    user_id: int

    class Config:
        from_attributes = True