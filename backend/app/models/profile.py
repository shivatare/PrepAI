from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.database import Base


class Profile(Base):

    __tablename__ = "profiles"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    phone = Column(
        String,
        nullable=True
    )

    college = Column(
        String,
        nullable=True
    )

    degree = Column(
        String,
        nullable=True
    )

    branch = Column(
        String,
        nullable=True
    )

    graduation_year = Column(
        Integer,
        nullable=True
    )

    skills = Column(
        String,
        nullable=True
    )

    experience = Column(
        String,
        nullable=True
    )

    bio = Column(
        String,
        nullable=True
    )

    linkedin = Column(
        String,
        nullable=True
    )

    github = Column(
        String,
        nullable=True
    )

    portfolio = Column(
        String,
        nullable=True
    )

    user = relationship(
        "User",
        back_populates="profile"
    )
    