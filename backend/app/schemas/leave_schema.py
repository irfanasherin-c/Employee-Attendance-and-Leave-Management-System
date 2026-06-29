from pydantic import BaseModel
from datetime import date
from uuid import UUID


class LeaveCreate(BaseModel):

    leave_date: date

    reason: str


#add anew schema for showing name in table instead of uuid
class EmployeeInfo(BaseModel):

    name: str

    class Config:
        from_attributes = True


class LeaveResponse(BaseModel):

    id: UUID

    # Instead of returning employee_id(UUID),
    # we return the related employee object.
    # SQLAlchemy gets this from the relationship
    # created in leave_model.py.
    employee: EmployeeInfo

    leave_date: date

    reason: str

    status: str

    class Config:
        from_attributes = True #This tells Pydantic:You will receive SQLAlchemy model objects, and you should read their attributes to create the response.Without it, returning a SQLAlchemy Leave object directly would cause response validation problems.