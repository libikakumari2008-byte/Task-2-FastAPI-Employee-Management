
# Employee Management API

## Project Description
This project is developed using FastAPI.
It helps to manage employee tasks and their status.

## Technologies Used
- Python
- FastAPI
- Uvicorn
- Pydantic

## API Features

### 1. GET /
Checks whether the API is running successfully.

### 2. GET /employees
Displays all employee details.

### 3. POST /employees
Adds a new employee with name and task.
Default status is Pending.

### 4. PUT /employees/{employee_name}
Updates the employee task status.

## Testing Results

- GET Home – Successful
- GET Employees – Successful
- POST Add Employee – Successful
- PUT Update Status – Successful

## How to Run

Install required packages:

pip install fastapi uvicorn

Run the application:

uvicorn main:app --reload

Open API documentation:

http://127.0.0.1:8000/docs

## Project Status
Completed
