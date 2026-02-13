from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models.department import Department
from app.models.employee import Employee

router = APIRouter(prefix="/api/departments")

@router.post("/")
def create_department(name: str, db: Session = Depends(get_db)):
    dept = Department(name=name)

    try:
        db.add(dept)
        db.commit()
        db.refresh(dept)
        return dept

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Department already exists"
        )

@router.get("/")
def get_departments(db: Session = Depends(get_db)):
    return db.query(Department).all()

@router.delete("/{dept_id}")
def delete_department(dept_id: int, db: Session = Depends(get_db)):

    dept = db.get(Department, dept_id)
    if not dept:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    employee_exists = db.query(Employee)\
        .filter(Employee.department_id == dept_id)\
        .first()

    if employee_exists:
        raise HTTPException(
            status_code=409,
            detail="Department has employees"
        )

    db.delete(dept)
    db.commit()

    return {"message": "Department deleted"}
