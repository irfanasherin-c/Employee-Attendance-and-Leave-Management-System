#This file creates the leave_requests table in PostgreSQL
from sqlalchemy import Column, String, Date, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship#to show employee name instaed of uuid when the table appears

import uuid

from app.database.base import Base


class Leave(Base):

    __tablename__ = "leave_requests"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    employee_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),#foreign key Creates a relationship with another table
        nullable=False, #means emp id must exists
    )

    leave_date = Column(
        Date,
        nullable=False
    )

    reason = Column(
        String,
        nullable=False
    )

    status = Column(
        String,
        default="Pending"
    )
    #this reltnship is for showing emp name instead of uuid and To do this, we need to create a relationship between the Leave and User models
    employee = relationship(
    "User",
    back_populates="leaves"
)