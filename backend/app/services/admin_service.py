from sqlalchemy.orm import Session #A Session is our communication channel with PostgreSQL
#without  asession, python cannot do operation on db records

from app.models.user import User
from uuid import UUID
from fastapi import HTTPException #for error handlings

from app.utils.password_handler import (
    hash_password
)

#for getting every details for admin in admin dashboard such as tot employess,leave status,leave applied,attendanec,etc..
from datetime import datetime

from app.models.attendance_model import Attendance
from app.models.leave_model import Leave #for viewing all leave requests


def create_employee(
    data,
    db: Session
):

    existing_user = db.query(User).filter( #.query is searching the db
        User.email == data.email
    ).first()

    if existing_user:

        raise HTTPException( #httpexception tells api that this req failed
            status_code=409, #409 means conflicts..since the mail already exists
            detail="Employee already exists" #error msg return to the frntnd
        )

    new_employee = User(
        name=data.name,
        email=data.email,
        password=hash_password(
            data.password
        ),
        role="employee"
    )

    db.add(new_employee)

    db.commit() #commmit is for storing data permenantly..

    db.refresh(new_employee) #refresh() reloads the object from the database so new_employee.id, new_employee.created_at, etc., contain the database-generated values

    return {
        "message": "Employee Created Successfully"
    }


def get_all_employees(
    db: Session
):

    employees = db.query(User).filter(
        User.role == "employee"
    ).all()

    return employees


#to get each employee by id
def get_employee_by_id(
    employee_id: UUID,
    db: Session
):

    employee = db.query(User).filter(
        User.id == employee_id,
        User.role == "employee"
    ).first()

    if not employee:

        raise HTTPException(
            status_code=404, #404 means requested employee doesn't exist
            detail="Employee not found"
        )

    return employee


#to update employee by admin
def update_employee(
    employee_id: UUID,
    data,
    db: Session
):

    employee = db.query(User).filter(
        User.id == employee_id,
        User.role == "employee"
    ).first()

    if not employee:

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    employee.name = data.name

    employee.email = data.email

    db.commit()

    db.refresh(employee) #Reloads latest values from database.

    return employee


#dlt employee
def delete_employee(
    employee_id: UUID,
    db: Session
):

    employee = db.query(User).filter(
        User.id == employee_id,
        User.role == "employee"
    ).first()

    if not employee:

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    # Delete all attendance records of the employee first.
    # attendance.employee_id is a Foreign Key referencing users.id.
    # PostgreSQL does not allow deleting the parent (User)
    # while child records (Attendance) still exist.
    db.query(Attendance).filter(
        Attendance.employee_id == employee_id
    ).delete()

    # Delete all leave requests of the employee.
    # This avoids foreign key constraint errors
    # from the leave_requests table.
    db.query(Leave).filter(
        Leave.employee_id == employee_id
    ).delete()

    # Now it is safe to delete the employee.
    db.delete(employee)

    db.commit() #this one is imp..no operation will be performed withoput this

    return {
        "message": "Employee Deleted Successfully"
    }


#to view leave req
def get_all_leave_requests(
    db: Session
):

    leaves = db.query(
        Leave
    ).order_by(
        Leave.leave_date.desc() #Latest leave requests appear first
    ).all()

    return leaves


#to approve leave req
def approve_leave(
    leave_id,
    db: Session
):

    leave = db.query(
        Leave
    ).filter(
        Leave.id == leave_id
    ).first()

    if not leave:

        raise HTTPException(
            status_code=404,
            detail="Leave request not found."
        )

    leave.status = "Approved"

    db.commit()

    db.refresh(leave)

    return leave


#leave req rejection by admin
def reject_leave(
    leave_id,
    db: Session
):

    leave = db.query(
        Leave
    ).filter(
        Leave.id == leave_id
    ).first()

    if not leave:

        raise HTTPException(
            status_code=404,
            detail="Leave request not found."
        )

    leave.status = "Rejected"

    db.commit()

    db.refresh(leave)

    return leave


#for getting every details of employee in admin dashboard
def admin_dashboard(
    db: Session
):

    total_employees = db.query(
        User
    ).filter(
        User.role == "employee"
    ).count()

    today = datetime.utcnow().date()

    today_attendance = db.query(
        Attendance
    ).filter(
        Attendance.attendance_date == today
    ).count()

    pending_leaves = db.query(
        Leave
    ).filter(
        Leave.status == "Pending"
    ).count()

    return {

        "total_employees": total_employees,

        "today_attendance": today_attendance,

        "pending_leaves": pending_leaves

    }