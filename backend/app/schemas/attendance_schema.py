from pydantic import BaseModel
from datetime import date, datetime
from uuid import UUID


# This schema is used to display
# employee details instead of UUID.
class EmployeeInfo(BaseModel):

    name: str

    class Config:

        from_attributes = True


# This schema is used when the backend
# sends attendance data to the frontend.
class AttendanceResponse(BaseModel):

    id: UUID

    # Instead of returning only UUID,
    # return the related employee object.
    employee: EmployeeInfo

    attendance_date: date

    check_in: datetime | None

    check_out: datetime | None

    # Stores attendance status.
    # Example:
    # Present
    # Late
    status: str

    class Config:

        from_attributes = True