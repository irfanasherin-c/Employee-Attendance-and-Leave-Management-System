#attendance_model.py
from sqlalchemy import Column, Date, DateTime, ForeignKey,String
from sqlalchemy.dialects.postgresql import UUID

from datetime import datetime
import uuid

from app.database.base import Base
from sqlalchemy.orm import relationship


class Attendance(Base):#creates new table

    __tablename__ = "attendance"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    employee_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False
    )

    attendance_date = Column(
        Date,
        default=datetime.utcnow().date
    )

    check_in = Column(
        DateTime,
        nullable=True
    )

    check_out = Column(
        DateTime,
        nullable=True
    )
    # Stores attendance status.
# Example:
# Present
# Late
    status = Column(
        String,
        nullable=False,
        default="Present"
    )
    # Relationship with User table.
# Allows accessing employee details
# like attendance.employee.name.
    employee = relationship(
        "User",
        back_populates="attendance"
    )