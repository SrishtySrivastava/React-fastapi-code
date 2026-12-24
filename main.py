
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from database import Base, get_data, engine
from sqlalchemy.orm import Session
from schemas import Student_schema
from models import Student

Base.metadata.create_all(bind=engine)

app = FastAPI()

# this is for static data
# student_data = [
#     {
#         "student_id": 1,
#         "name": "srishty srivastava",
#         "age": 21,
#         "college": "mit"
#     },
#     {
#         "student_id": 2,
#         "name": "sakshi srivastava",
#         "age": 28,
#         "college": "du"
#     },
#     {
#         "student_id": 3,
#         "name": "prachi srivastava",
#         "age": 25,
#         "college": "miet"
#     },
# ]


@app.get("/")
def student_details(db: Session = Depends(get_data)):
    student = db.query(Student).all()

    return {
        "message": "data fetch successfully",
        "data": student
    }


@app.post("/student_data")
def student_data_entry(new_data: Student_schema, db: Session = Depends(get_data)):
    new_student = Student(
        student_id=new_data.student_id,
        name=new_data.name,
        age=new_data.age,
        college=new_data.college
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "message": "data added successfully",
        "data": new_student
    }


@app.get("/student_one/{student_id}")
def student_one(student_id: int, db: Session = Depends(get_data)):
    student = db.query(Student).filter(
        Student.student_id == student_id
    ).first()

    return {
        "message": "data fetch successfully",
        "data": student
    }


@app.put("/student_update/{student_id}")
def student_update(student_id: int, update_student: Student_schema, db: Session = Depends(get_data)):
    student = db.query(Student).filter(
        Student.student_id == student_id
    ).first()

    
    student.student_id = update_student.student_id
    student.name = update_student.name
    student.age = update_student.age
    student.college = update_student.college

    db.commit()
    db.refresh(student)

    return {
        "message": "data updated successfully",
        "data": student
    }


@app.delete("/student_delete/{student_id}")
def student_delete(student_id: int, db: Session = Depends(get_data)):
    student = db.query(Student).filter(
        Student.student_id == student_id
    ).first()

    
    db.delete(student)
    db.commit()

    return {
        "message": "data deleted successfully"
    }


# important
# this is added so that frontend and backend can run on different port
# and backend does not block the frontend port

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
