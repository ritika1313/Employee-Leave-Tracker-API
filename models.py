from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime, timezone, date

# Employee Section:
class Employee(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str = Field(index=True, unique=True)
    department: str

class EmployeeCreate(SQLModel):
    name: str
    email: str
    department: str

class EmployeeRead(SQLModel):
    id: int
    name: str
    email: str
    department: str

class EmployeeUpdate(SQLModel):
    name: Optional[str] = None
    email: Optional[str] = None
    department: Optional[str] = None

# Leave Section:
class Leave(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    employee_id: int = Field(foreign_key="employee.id")
    leave_type: str
    start_date: date
    end_date: date
    reason: str
    status: str = "Pending"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc)) 

class LeaveCreate(SQLModel):
    employee_id: int
    leave_type: str
    start_date: date
    end_date: date
    reason: str

class LeaveRead(SQLModel):
    id: int
    employee_id: int
    leave_type: str
    start_date: date
    end_date: date
    reason: str
    status: str
    created_at: datetime

class LeaveUpdate(SQLModel):
    status: Optional[str] = None
    reason: Optional[str] = None


