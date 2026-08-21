from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database.database import Base


class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    filename = Column(String, nullable=False)

    filepath = Column(String, nullable=False)

    filetype = Column(String)

    filesize = Column(Integer)

    parsed_text = Column(String)

    skills = Column(String)

    education = Column(String)

    experience = Column(String)

    projects = Column(String)

    certifications = Column(String)

    user = relationship(
        "User",
        back_populates="resume"
    )


print("Loaded Resume model from:", __file__)