from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app=FastAPI()
student_data=[
    {   "student_id":1,
        "name":"srishty srivastava",
        "age":21,
        "college":"mit"
    },
    {
        "student_id":2,
            "name":"sakshi srivastava",
            "age":28,
            "college":"du"
        },
        {
            "student_id":3,
                "name":"prachi srivastava",
                "age":25,
                "college":"miet"
            },
]

@app.get("/")
def student_details():
    return { "message":"data fetch successfully",
            "data":student_data
    }
@app.post("/student_data")
def student_data_entry(new_student:dict):
    student_data.append(new_student)
    return {
        "message":"data added successfully",
        "data":new_student}
@app.get("/student_one/{student_id}")
def student_one(student_id:int):
    for student in student_data:
        if student["student_id"]==student_id:
            return {
                "message":"data fetch successfully",
                "data":student
            }
@app.put("/student_update/{student_id}")
def student_update(student_id:int,update_student:dict):
    for student in student_data:
        if student["student_id"]==student_id:
            student.update(update_student)
            return{
                "message":"data updated successfully",
                "data":student
            }
@app.delete("/student_delete/{student_id}")
def student_delete(student_id:int):
    for student in student_data:
        if student["student_id"]==student_id:
            student_data.remove(student)
            return{
                "message":"data deleted successfully"
            }
# important
# this is added so that frontend and backend can run on different port and backend does not block the frontend port 
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)