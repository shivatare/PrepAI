from sqlalchemy import Column, Integer, String

from app.database.database import Base
from sqlalchemy.orm import relationship

class User(Base):

    __tablename__ = "users"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    full_name = Column(
        String,
        nullable=False
    )


    email = Column(
        String,
        unique=True,
        nullable=False,
        index=True
    )


    password = Column(
        String,
        nullable=False
    )

    profile = relationship(
    "Profile",
    back_populates="user",
    uselist=False,
    cascade="all, delete-orphan"
)

    resume = relationship(
        "Resume",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan"
)