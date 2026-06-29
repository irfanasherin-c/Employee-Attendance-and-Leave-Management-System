#The Service is the heart of the application. It contains the business rules.
from sqlalchemy.orm import Session # We need a database session.Without it we cannot query PostgreSQL

from app.models.user import User

from app.utils.password_handler import (
    verify_password
)
from app.utils.jwt_handler import (
    create_access_token
)
#creating a function responsible only for login business logic
def login_user(
    email: str,
    password: str,
    db: Session
):
    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        return {
            "message": "User not found"
        }
    
    if not verify_password(
        password,#the pass user typed
        user.password#hashed pass stored in db
    ):
        return {
            "message": "Invalid password"
        }
    #to create access token
    token = create_access_token(
        {
            "email": user.email,
            "role": user.role
        }
    )

    return {
        "token": token,
        "role": user.role,
        "name": user.name
    }
    