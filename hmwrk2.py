from datetime import date

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

employees: dict[int, dict] = {}


class EmployeeBase(BaseModel):
    full_name: str = Field(min_length=3)
    email: EmailStr
    hired_at: date


class EmployeeCreate(EmployeeBase):
    salary: float = Field(gt=0)
    hr_note: str | None = None


class EmployeeOut(EmployeeBase):
    id: int


@app.post("/employees", status_code=201, response_model=EmployeeOut)
def create_employee(employee: EmployeeCreate):
    employee_id = len(employees) + 1
    record = {"id": employee_id, **employee.model_dump()}
    employees[employee_id] = record
    return record


@app.get("/employees", response_model=list[EmployeeOut])
def list_employees():
    return list(employees.values())


@app.get("/employees/{employee_id}", response_model=EmployeeOut)
def get_employee(employee_id: int):
    if employee_id not in employees:
        raise HTTPException(status_code=404, detail="თანამშრომელი ვერ მოიძებნა")
    return employees[employee_id]