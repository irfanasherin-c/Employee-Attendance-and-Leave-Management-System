# here We'll add one function that calculates:

# Present Days
# Approved Leaves
# Pending Leaves

# using the logged-in employee's ID.
#employee_service.py
from app.models.attendance_model import Attendance
from app.models.leave_model import Leave


#for getting employee dashboard statistics
def employee_dashboard(

    current_user,

    db

):

    # Total days employee was present.
    present_days = db.query(

        Attendance

    ).filter(

        Attendance.employee_id == current_user.id,

        Attendance.status == "Present"

    ).count()

    # Total late attendance.
    late_days = db.query(

        Attendance

    ).filter(

        Attendance.employee_id == current_user.id,

        Attendance.status == "Late"

    ).count()

    # Total approved leaves.
    approved_leaves = db.query(

        Leave

    ).filter(

        Leave.employee_id == current_user.id,

        Leave.status == "Approved"

    ).count()

    # Total pending leave requests.
    pending_leaves = db.query(

        Leave

    ).filter(

        Leave.employee_id == current_user.id,

        Leave.status == "Pending"

    ).count()

    return {

        "present_days": present_days,

        "late_days": late_days,

        "approved_leaves": approved_leaves,

        "pending_leaves": pending_leaves

    }