#attendance_service.py
from datetime import datetime

from fastapi import HTTPException

from app.models.attendance_model import Attendance
from app.models.user import User

#tocheckin
def check_in(
    current_user,
    db
):

    # Gets today's date according to the system's local time.
    today = datetime.now().date()

    existing_attendance = db.query(
        Attendance
    ).filter(
        #here we have both condiotions since an employee can checkin and checkout daily..
        Attendance.employee_id == current_user.id,
        Attendance.attendance_date == today
    ).first()

    if existing_attendance:
        #Employee cannot check in twice
        raise HTTPException(
            status_code=400,
            detail="Attendance already marked for today."
        )

    # Current local time
    current_time = datetime.now()

    # If employee checks in before or at 9:30,
    # mark as Present.
    # Otherwise mark as Late.
    status = (
        "Present"
        if current_time.hour < 9
        or (
            current_time.hour == 9
            and current_time.minute <= 30
        )
        else "Late"
    )

    attendance = Attendance(  #Creates a new attendance object

        employee_id=current_user.id,

        attendance_date=today,

        check_in=current_time,

        status=status

    )

    db.add(attendance)

    db.commit()

    db.refresh(attendance)

    return attendance


#to checkout
def check_out(
    current_user,
    db
):

    today = datetime.now().date()

    attendance = db.query(
        Attendance
    ).filter(
        Attendance.employee_id == current_user.id, #Only the logged-in employee.
        Attendance.attendance_date == today #Only today's record
    ).first()

    #when someone forget to checkin a day,then he willl not alloed to checkout
    if not attendance:

        raise HTTPException(
            status_code=404,
            detail="Check-in not found for today."
        )

    if attendance.check_out:  #when checkout twice in a day

        raise HTTPException(
            status_code=400,
            detail="Already checked out."
        )

    attendance.check_out = datetime.now()

    db.commit()

    db.refresh(attendance) #Reloads latest database values

    return attendance


#to show the attendence history for each employee
def get_attendance_history(
    current_user,
    db
):

    attendance = db.query(
        Attendance
    ).filter(
        Attendance.employee_id == current_user.id
    ).order_by(
        Attendance.attendance_date.desc() #Newest attendance appears first
    ).all() #Returns every matching record.Not just one

    return attendance #returns a list


#to view today's attendance of all employees (Admin)
def get_today_attendance(
    db
):

    today = datetime.now().date()

    attendance = db.query(
        Attendance
    ).join(
        User,
        Attendance.employee_id == User.id
    ).filter(
        Attendance.attendance_date == today
    ).order_by(
        User.name
    ).all()

    return attendance