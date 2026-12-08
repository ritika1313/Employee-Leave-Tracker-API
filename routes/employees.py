from fastapi import APIRouter, Depends, Query, HTTPException
from sqlmodel import Session, select
from models import Employee, EmployeeRead, EmployeeCreate, EmployeeUpdate
from database import get_session

router = APIRouter(prefix="/employees",tags=["employees"])

@router.post("/",response_model=EmployeeRead)
def create_employee(employee: EmployeeCreate, session: Session=Depends(get_session)):
    db_employee = Employee(**employee.model_dump())
    session.add(db_employee)
    session.commit()
    session.refresh(db_employee)
    return db_employee

@router.get("/",response_model=list[EmployeeRead])
def list_employee(
    employee_name: str | None = Query(None, description="Filter by employee name"),
    skip: int = Query(0, ge=0, description="Number of employees to skip"),
    limit: int = Query(10, ge=1,le=50, description="Max employees to return"),
    session: Session = Depends(get_session)
):
    query = select(Employee)

    if employee_name:
        query = query.where(Employee.name == employee_name)

    query = query.offset(skip).limit(limit)

    employees = session.exec(query).all()
    return employees

@router.get("/{employee_id}",response_model=EmployeeRead)
def get_employee(employee_id: int, session: Session = Depends(get_session)):
    employee = session.get(Employee, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee Not Found")
    return employee

@router.patch("/{employee_id}", response_model=EmployeeRead)
def update_employee(employee_id: int, update: EmployeeUpdate, session: Session = Depends(get_session)):
    employee = session.get(Employee, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="No Employee")

    update_data = update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(employee, key,value)

    session.add(employee)
    session.commit()
    session.refresh(employee)
    return employee

@router.delete("/{employee_id}")
def delete_employee(employee_id: int, session: Session = Depends(get_session)):
    employee = session.get(Employee, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="No review")

    session.delete(employee)
    session.commit()
    return {"message": "Employee deleted"}

