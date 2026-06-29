from sqlalchemy.orm import Session

from app.services.leave_service import (
    apply_leave,
    get_leave_history
)


def apply_leave_controller(

    current_user,

    data,

    db: Session

):

    return apply_leave(
        current_user,
        data,
        db
    )
#leave history controller
def get_leave_history_controller(

    current_user,

    db: Session

):

    return get_leave_history(
        current_user,
        db
    )