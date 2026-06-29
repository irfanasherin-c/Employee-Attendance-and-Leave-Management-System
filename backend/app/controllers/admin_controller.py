#This controller(file) will be very small. Its job is simply to receive the request from the route and pass it to admin_service.py.
# The controller itself doesn't use the database directly.It simply passes the session to the service
#controller recieves req from route and it simly forwards the req
from sqlalchemy.orm import Session
from uuid import UUID

from app.services.admin_service import (
    create_employee,
    get_all_employees,
    get_employee_by_id,
    update_employee,
    delete_employee,
    get_all_leave_requests,
    approve_leave,
    reject_leave,
    admin_dashboard
)

#to create employees
def create_employee_controller(
    data, #our schema creates an objeect and that obj becomes data
    db: Session
):

    return create_employee(
        data,
        db
    )
#to get all of the employees
def get_all_employees_controller(
    db: Session
):

    return get_all_employees(
        db
    )
#employee by id
def get_employee_by_id_controller(
    employee_id: UUID,
    db: Session
):

    return get_employee_by_id(
        employee_id,
        db
    )
#to update:This controller receives the update request from the Route
def update_employee_controller(
    employee_id: UUID,
    data,#here data is employeeupdateschema..it contains data.name and data.email
    db: Session #db session passed from route to controller and thereby to service
):
#controller forwards everythng to service
    return update_employee(
        employee_id,
        data,
        db
    )
#delete opertn
def delete_employee_controller(
    employee_id: UUID,
    db: Session
):

    return delete_employee(
        employee_id,
        db
    )
#leave req
def get_all_leave_requests_controller(
    db: Session
):

    return get_all_leave_requests(
        db
    )
#leave req approval
def approve_leave_controller(

    leave_id,

    db: Session

):

    return approve_leave(
        leave_id,
        db
    )
#leave req rejection controller
def reject_leave_controller(

    leave_id,

    db: Session

):

    return reject_leave(
        leave_id,
        db
    )
#admin dashboard
def admin_dashboard_controller(

    db: Session

):

    return admin_dashboard(
        db
    )