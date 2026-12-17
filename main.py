from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Employee Management API",
    description="API for managing employee tasks",
    version="1.0.0"
)

employees = []

class Employee(BaseModel):
    name: str
    task: str

class StatusUpdate(BaseModel):
    status: str

@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Management API",
        "status": "Running Successfully"
    }

@app.post("/employees")
def add_employee(employee: Employee):
    employee_data = {
        "name": employee.name,
        "task": employee.task,
        "status": "Pending"
    }
    employees.append(employee_data)

    return {
        "message": "Employee added successfully!",
        "employee": employee_data
    }

@app.get("/employees")
def view_employees():
    return {
        "total_employees": len(employees),
        "employees": employees
    }

@app.put("/employees/{employee_name}")
def update_status(employee_name: str, update: StatusUpdate):
    for employee in employees:
        if employee["name"] == employee_name:
            employee["status"] = update.status
            return {
                "message": "Status updated successfully!",
                "employee": employee
            }

    return {"message": "Employee not found!"}
