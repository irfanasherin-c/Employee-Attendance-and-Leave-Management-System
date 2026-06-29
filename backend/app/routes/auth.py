#APIRouter:Creates the authentication router.
#Depends:This is a FastAPI feature called Dependency Injection
# Depends(get_db)
    # ↓
# Database Session
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.schemas.user_schema import LoginRequest#This(loginreq) validates the incoming JSON
from app.controllers.auth_controller import (
    login_controller
)
from app.utils.auth_dependency import (
    get_current_user
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login")
def login(
    request: LoginRequest,#Accept JSON and validate it using the LoginRequest schema.
    db: Session = Depends(get_db)
):
#this simply forwards the request
    return login_controller(
        request.email,
        request.password,
        db
    )
#this router is only to send jwt
@router.get("/me")
def get_me(
    current_user=Depends(get_current_user)
):

    return {
        "id": str(current_user.id),
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role
    }