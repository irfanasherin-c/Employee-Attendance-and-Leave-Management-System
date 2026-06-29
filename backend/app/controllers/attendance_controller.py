#attendance_controller.py
from sqlalchemy.orm import Session

from app.services.attendance_service import (
    check_in,
    check_out,
    get_attendance_history,
    get_today_attendance
)

#This controller simply forwards the request to the service.
def check_in_controller(

    current_user,

    db: Session

):
#Calls the service and returns its result
    return check_in(
        current_user,
        db
    )
#checkout
def check_out_controller(

    current_user,

    db: Session

):

    return check_out(
        current_user,
        db
    )
#creates a controller for attend history
def get_attendance_history_controller(

    current_user,

    db: Session

):

    return get_attendance_history(
        current_user,
        db
    )
#controller for admin to view today's attendance
def get_today_attendance_controller(

    db: Session

):

    return get_today_attendance(
        db
    )