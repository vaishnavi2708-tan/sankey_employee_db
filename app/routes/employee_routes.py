from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models.employee import Employee

router = APIRouter(prefix="/api/employees")

@router.post("/")
def create_employee(emp: dict, db: Session = Depends(get_db)):
    new_emp = Employee(**emp)
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp

@router.get("/")
def get_employees(db: Session = Depends(get_db)):

    employees = db.query(Employee)\
        .options(
            joinedload(Employee.department),
            joinedload(Employee.manager)
        ).all()

    return employees
