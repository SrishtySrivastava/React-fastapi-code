from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import Base
class Student_schema(Base):
    __tablename__="Student_table"
    student_id=Column(Integer,primary_key=True)
    name=Column(String)
    age=Column(Integer)
    college=Column(String)
    

