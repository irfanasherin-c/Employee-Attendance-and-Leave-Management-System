#This is the brain of the Leave Module.
from app.models.leave_model import Leave


def apply_leave(

    current_user,

    data,#contains leave date and reason

    db

):

    leave = Leave(

        employee_id=current_user.id,

        leave_date=data.leave_date,

        reason=data.reason

    )

    db.add(leave)

    db.commit()

    db.refresh(leave)

    return leave
#to get employee his leave history or statuis
def get_leave_history(
    current_user,
    db
):

    leaves = db.query(
        Leave
    ).filter(
        Leave.employee_id == current_user.id
    ).order_by(
        Leave.leave_date.desc()
    ).all()

    return leaves