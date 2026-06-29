#attendance.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db

from app.utils.auth_dependency import (
    get_current_user
)
from app.utils.role_checker import (
    admin_only
)
from app.controllers.attendance_controller import (
    check_in_controller,
    check_out_controller,
    get_attendance_history_controller,
    get_today_attendance_controller
)

from app.schemas.attendance_schema import (
    AttendanceResponse
)
#Creates Attendance routes
router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)

#checkin
@router.post(
    "/check-in",
    response_model=AttendanceResponse #Returns attendance details after successful check-in
)
def check_in(

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)#Gets the logged-in employee from JWT.

):
#Moves request
    return check_in_controller(
        current_user,
        db
    )
#checkout
@router.post(
    "/check-out",
    response_model=AttendanceResponse
)
def check_out(

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    return check_out_controller(
        current_user,
        db
    )
#attendance history route
@router.get(
    "/history",
    response_model=list[AttendanceResponse]
)
def attendance_history(

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    return get_attendance_history_controller(
        current_user,
        db
    )
# Admin route to view today's attendance
@router.get(
    "/admin/today",
    response_model=list[AttendanceResponse]
)
def today_attendance(

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    # Only admins can access this route
    admin_only(current_user)

    return get_today_attendance_controller(
        db
    )