
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlmodel import Session, select
from models import Leave, LeaveRead, LeaveCreate, LeaveUpdate
from database import get_session

router = APIRouter(prefix="/leaves", tags=["leaves"])


# CREATE LEAVE
@router.post("/", response_model=LeaveRead)
def create_leave(leave: LeaveCreate, session: Session = Depends(get_session)):
    db_leave = Leave(**leave.model_dump())

    session.add(db_leave)
    session.commit()
    session.refresh(db_leave)

    return db_leave


# GET ALL LEAVES + FILTER + PAGINATION
@router.get("/", response_model=list[LeaveRead])
def list_leave(
    employee_id: int | None = Query(None),
    status: str | None = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=50),
    session: Session = Depends(get_session)
):
    query = select(Leave)

    if employee_id:
        query = query.where(Leave.employee_id == employee_id)

    if status:
        query = query.where(Leave.status == status)

    query = query.offset(skip).limit(limit)

    leaves = session.exec(query).all()
    return leaves


# GET LEAVE BY ID
@router.get("/{leave_id}", response_model=LeaveRead)
def get_leave(leave_id: int, session: Session = Depends(get_session)):
    leave = session.get(Leave, leave_id)

    if not leave:
        raise HTTPException(status_code=404, detail="Leave not found")

    return leave


# UPDATE LEAVE
@router.patch("/{leave_id}", response_model=LeaveRead)
def update_leave(
    leave_id: int,
    update: LeaveUpdate,
    session: Session = Depends(get_session)
):
    leave = session.get(Leave, leave_id)

    if not leave:
        raise HTTPException(status_code=404, detail="Leave not found")

    update_data = update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(leave, key, value)

    session.add(leave)
    session.commit()
    session.refresh(leave)

    return leave


# DELETE LEAVE
@router.delete("/{leave_id}")
def delete_leave(leave_id: int, session: Session = Depends(get_session)):
    leave = session.get(Leave, leave_id)

    if not leave:
        raise HTTPException(status_code=404, detail="Leave not found")

    session.delete(leave)
    session.commit()

    return {"message": "Leave deleted"}
