from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware #to connect fastapi to frontend

from app.database.db import (
    engine,
    SessionLocal)
from app.database.base import Base
#calling the funcn,create_default_admin that is created in session.py
from app.database.seed import (
    create_default_admin
)
#import route auth from router folder
from app.routes.auth import (
    router as auth_router
)
#import route admin fro router
from app.routes.admin import (
    router as admin_router
)
#for employee after login
from app.routes.employee import (
    router as employee_router
)
#for attendemce router
from app.routes.attendance import (
    router as attendance_router
)
#for leave
from app.routes.leave import (
    router as leave_router
)

# Create all database tables
Base.metadata.create_all(bind=engine)

#to create admin
db = SessionLocal()

create_default_admin(db)

db.close()

app = FastAPI(
    title="Employee Attendance & Leave Management System",
    version="1.0.0"
)

#cors
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # For development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#to include  auth router:
app.include_router(auth_router)

#to include admin router
app.include_router(admin_router)

#for employee router(after login)
app.include_router(employee_router)

#atttendance
app.include_router(
    attendance_router
)

#leave
app.include_router(
    leave_router
)


@app.get("/")
def home():

    return {

        "message": "Employee Attendance & Leave Management System API"

    }