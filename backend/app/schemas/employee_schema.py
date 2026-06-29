#The schema's only job is to validate incoming data. It doesn't insert anything into the database
from pydantic import BaseModel, EmailStr #emailstr is to validate the email and it automtically rfeturns error when someone typed invalid email

from uuid import UUID
#for incoming data
class EmployeeCreate(BaseModel):

    name: str

    email: EmailStr

    password: str

#for outgoing data
class EmployeeResponse(BaseModel):

    id: UUID

    name: str

    email: EmailStr

    role: str

    class Config:

        from_attributes = True #to make the fastapi understands SQLAlchemy model objects...without this fastapi expects a dict not the sqlalchemyobject
#to update employees by admin
class EmployeeUpdate(BaseModel):

    name: str

    email: EmailStr