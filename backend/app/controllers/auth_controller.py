from sqlalchemy.orm import Session#The controller also needs access to the database session

from app.services.auth_service import (
    login_user
)

#This function receives the login details from the Route
def login_controller(
    email: str,
    password: str,
    db: Session
):
#Instead of writing business logic here, we simply call the service.
    return login_user(
        email,
        password,
        db
    )