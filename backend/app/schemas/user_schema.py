from pydantic import BaseModel, EmailStr #Every Pydantic Schema inherits from BaseModel
class LoginRequest(BaseModel):
    email: EmailStr
    password: str