from pydantic import BaseModel, ConfigDict

class Student_schema(BaseModel):
    student_id: int
    name: str
    age: int
    college: str

    model_config = ConfigDict(from_attributes=True)
