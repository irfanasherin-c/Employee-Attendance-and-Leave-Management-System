from sqlalchemy.orm import declarative_base#importing SQLAlchemy's model blueprint creator

Base = declarative_base() #This creates one common parent class.Every future model will inherit from this

# Import models here
from app.models.user import User #registers the User model with SQLAlchemy,so it knows this model exists and can create the corresponding database table
from app.models.attendance_model import Attendance
from app.models.leave_model import Leave