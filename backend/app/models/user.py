#This file represents the User entity of our application.
#This model will become the users table in PostgreSQL.
from sqlalchemy import Column, String, DateTime
from sqlalchemy.dialects.postgresql import UUID  #here uuid is given instead of simply id sinceIDs become unique across all systems.They are difficult to guess.
from uuid import uuid4#uuid4 to generate a new random uuid automatically
from datetime import datetime
from sqlalchemy.orm import relationship

from app.database.base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid4
    )

    name = Column(
        String,
        nullable=False
    )

    email = Column(
        String,
        unique=True,
        nullable=False
    )

    password = Column(
        String,
        nullable=False
    )

    role = Column(
        String,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow #automaticallyy save the current UTC (Coordinated Universal Time)whenever a new record is created.companies store everything in UTC.This keeps all timestamps consistent
    )
    #this reltnship is for showing emp name instead of uuid
    leaves = relationship(
    "Leave",
    back_populates="employee"
) #and now Now SQLAlchemy understands: User -> Many Leave Requests and Leave Request -> One User.. This is called a One-to-Many Relationship
    attendance = relationship(
    "Attendance",
    back_populates="employee"
)