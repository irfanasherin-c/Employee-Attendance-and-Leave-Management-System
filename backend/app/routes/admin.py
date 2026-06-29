#Routes never contain business logic.Routes simply call controllers
from fastapi import APIRouter, Depends
from uuid import UUID
from sqlalchemy.orm import Session

from app.database.db import get_db

from app.schemas.employee_schema import (
    EmployeeCreate,EmployeeResponse,EmployeeUpdate
)

from app.controllers.admin_controller import (
    create_employee_controller, 
    get_all_employees_controller,
    get_employee_by_id_controller,
    update_employee_controller,
    delete_employee_controller,
    get_all_leave_requests_controller,
    approve_leave_controller,
    reject_leave_controller,
    admin_dashboard_controller
)

from app.utils.auth_dependency import (
    get_current_user
)

from app.utils.role_checker import ( #Authorization...check whether the user is admin or not
    admin_only
)
#leave req
from app.schemas.leave_schema import (
    LeaveResponse
)

router = APIRouter(
    prefix="/admin",#Every endpoint begins with /admin
    tags=["Admin"] #Swagger groups these APIs under Admin instead of mixing everything together.
)
#to reg employees by admin
@router.post("/register-employee")
def register_employee(

    data: EmployeeCreate,#to convert json into employeecreate obj

    db: Session = Depends(get_db),#creates db sessiion automaticallyy

    current_user=Depends(get_current_user)

):

    admin_only(current_user)#reuese the funcn by simply calling it to check whether role is admin or not..since admin vcan only do the operations like add,delt,update employees

    return create_employee_controller(
        data,
        db
    )

#to get all the employees
@router.get(
        "/employees",
        response_model=list[EmployeeResponse] #Why response_model?This tells FastAPI:The response should follow the EmployeeResponse schema."It automatically removes unwanted fields (like password).It improves the Swagger documentation.It validates the response before sending it.
)

def get_all_employees(

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    admin_only(current_user)

    return get_all_employees_controller(
        db
    )

#to get employees by id
@router.get(
    "/employee/{employee_id}",
    response_model=EmployeeResponse
)
def get_employee_by_id(

    employee_id :UUID,

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    admin_only(current_user)

    return get_employee_by_id_controller(
        employee_id,
        db
    )
#to update employee
@router.put(
    "/employee/{employee_id}",
    response_model=EmployeeResponse
)
def update_employee(

    employee_id: UUID,

    data: EmployeeUpdate,

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    admin_only(current_user)

    return update_employee_controller(
        employee_id,
        data,
        db
    )
#dlt employee
@router.delete("/employee/{employee_id}")
def delete_employee(

    employee_id: UUID,

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    admin_only(current_user)

    return delete_employee_controller(
        employee_id,
        db
    )
#leave req
@router.get(
    "/leaves",
    response_model=list[LeaveResponse]
)
def get_all_leave_requests(

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    admin_only(current_user)

    return get_all_leave_requests_controller(
        db
    )
#leaave req approval route
@router.put(
    "/leave/{leave_id}/approve",
    response_model=LeaveResponse
)
def approve_leave(

    leave_id,

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    admin_only(current_user)

    return approve_leave_controller(
        leave_id,
        db
    )
#leave req rejection route
@router.put(
    "/leave/{leave_id}/reject",
    response_model=LeaveResponse
)
def reject_leave(

    leave_id,

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    admin_only(current_user)

    return reject_leave_controller(
        leave_id,
        db
    )
#route for admin dashboard
@router.get(
    "/dashboard"
)
def dashboard(

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    admin_only(current_user)

    return admin_dashboard_controller(
        db
    )