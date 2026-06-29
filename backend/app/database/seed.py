#from sqlalchemy.orm import Session
from sqlalchemy.orm import Session

from app.models.user import User
from app.utils.password_handler import (
    hash_password
)


def create_default_admin(
    db: Session
):

    admin = db.query(User).filter(
        User.role == "admin"
    ).first()

    if admin:
        return

    new_admin = User(
        name="Admin",
        email="admin@gmail.com",
        password=hash_password("admin123"),
        role="admin"
    )

    db.add(new_admin)

    db.commit()

    print("Default Admin Created")