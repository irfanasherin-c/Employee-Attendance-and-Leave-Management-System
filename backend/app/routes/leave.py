from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db

from app.utils.auth_dependency import (
    get_current_user
)

from app.controllers.leave_controller import (
    apply_leave_controller,get_leave_history_controller
)

from app.schemas.leave_schema import (
    LeaveCreate,
    LeaveResponse
)

router = APIRouter(
    prefix="/leave",
    tags=["Leave"]
)


@router.post(
    "/apply",
    response_model=LeaveResponse
)
def apply_leave(

    data: LeaveCreate,

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    return apply_leave_controller(
        current_user,
        data,
        db
    )
#routeof  getting leave history
@router.get(
    "/history",
    response_model=list[LeaveResponse]
)
def leave_history(

    db: Session = Depends(get_db),

    current_user = Depends(get_current_user)

):

    return get_leave_history_controller(
        current_user,
        db
    )