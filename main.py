from fastapi import FastAPI
from database import engine
from sqlmodel import SQLModel

from models import Employee, Leave
from routes.employees import router as employee_router
from routes.leaves import router as leave_router


app = FastAPI(
    title="Employee Leave Tracker API",
    description="This Employee Leave API Tracker will help Manager to track the employee leave, whether to accept or reject"
)

SQLModel.metadata.create_all(engine)

print("Registered tables:", SQLModel.metadata.tables.keys())
print("Database URL:", engine.url)

app.include_router(employee_router)
app.include_router(leave_router)

@app.get("/")
def root():
    return {"message": "Welcome to Employee Leave Tracker"}


