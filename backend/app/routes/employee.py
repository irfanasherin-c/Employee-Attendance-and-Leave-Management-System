#this file is for employee after login
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.utils.auth_dependency import get_current_user
from app.database.db import get_db

from app.controllers.employee_controller import (
    employee_dashboard_controller
)

router = APIRouter(
    prefix="/employee",
    tags=["Employee"]
)


@router.get("/profile")
def get_profile(

    current_user=Depends(get_current_user)

):

    return {

        "id": str(current_user.id),

        "name": current_user.name,

        "email": current_user.email,

        "role": current_user.role

    }


# Employee Dashboard Statistics
@router.get("/dashboard")
def employee_dashboard(

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    return employee_dashboard_controller(

        current_user,

        db

    )