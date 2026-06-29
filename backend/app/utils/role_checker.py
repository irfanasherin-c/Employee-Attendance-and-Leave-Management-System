#this file is for authorization to check whether the current user is admin or employee...if admin then they can reg,dlt,update employess,can approve leave,etc.... 
from fastapi import HTTPException


def admin_only(
    current_user
):

    if current_user.role != "admin":

        raise HTTPException(
            status_code=403,
            detail="Access Denied"
        )

    return current_user