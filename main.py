from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import StudentCreate
from database import SessionLocal
import models

app = FastAPI()
    
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
@app.post("/students")
def create_student(student:StudentCreate, db: Session = Depends(get_db)):
    new_student = models.Student(name = student.name, age = student.age)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    students = db.query(models.Student).all()
    return students

@app.get("/students/{student_id}")
def get_student(student_id:int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    
    if not student:
        raise HTTPException(status_code = 404, detail="Student not found")
    return student

@app.put("/students/{student_id}")
def update_student(student_id:int,updated_data:StudentCreate, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    
    if not student:
        raise HTTPException(status_code = 404, details = "Student not found")
    
    student.name = updated_data.name
    student.age = updated_data.age
    
    db.commit()
    db.refresh(student)
    
    return student

@app.delete("/students/{student_id}")
def delete_student(student_id:int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    
    if not student:
        raise HTTPException(status_code = 404, detail = "Student not found")
    
    db.delete(student)
    db.commit()
    
    return {"message": "Student deleted successfully"}



