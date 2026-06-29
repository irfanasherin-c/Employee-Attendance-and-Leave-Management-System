from sqlalchemy import create_engine#create_engine() creates a bridge between our FastAPI application and the PostgreSQL database
from sqlalchemy.orm import sessionmaker#A Session is like a conversation with the database......
# To actually perform operations like:
# Insert,Update,Delete,Select
# we need a Session.

DATABASE_URL = (
    "postgresql://postgres:irfa%40123@localhost:5432/employee_attendance_db"#default pg port
)#'@'in pass is replaced with'%40'

engine = create_engine( 
    DATABASE_URL
)

SessionLocal = sessionmaker(
    autocommit=False,#Changes are not saved automatically.
    autoflush=False,#We decide when data should be written.This gives us better control.
    bind=engine #Connects every Session created by SessionLocal to the database engine.
)

#dependency fun that provides a database Session whenever an API endpoint needs one.
def get_db():
    db = SessionLocal()

    try:
        yield db #FastAPI gives this Session to the API endpoint.

    finally:
        db.close() #After the request finishes, the Session is closed automatically.