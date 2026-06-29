#this file is to convert that token into the actual logged-in user,That's exactly what auth_dependency.py does.
from fastapi import Depends, HTTPException #HttpException is used when something goes wrong..it automatically returns proper HTTP errors like 401 Unauthorized,404 Not Found,403 Forbidden
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials #This HTTPBearer creates a security scheme...ie it asks swagger for Bearer Token.and This HTTPAuthorizationCredentials represents the Authorization Header
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.models.user import User
from app.utils.jwt_handler import (
    decode_access_token
)

security = HTTPBearer()#stores HTTP Bearer configuration


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):

    token = credentials.credentials

    payload = decode_access_token(token)

    if not payload:

        raise HTTPException(
            status_code=401,#un authorized
            detail="Invalid Token"#detail:human readable msg 
        )

    user = db.query(User).filter(
        User.email == payload["email"]
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User Not Found"
        )

    return user