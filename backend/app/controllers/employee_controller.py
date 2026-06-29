from sqlalchemy.orm import Session

from app.services.employee_service import (
    employee_dashboard
)


# This controller simply forwards the request to the service.
def employee_dashboard_controller(

    current_user,

    db: Session

):

    return employee_dashboard(

        current_user,

        db

    )