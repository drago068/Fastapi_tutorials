from fastapi import FastAPI
from pydantic import BaseModel,Field

app = FastAPI()

class Student(BaseModel):
    name : str = Field(min_length = 3 ,max_length=20)
    age : int = Field(gt = 0, lt = 30)
    department : str

@app.get("/")
def greet():
    return {"Message" : "welcome"}

@app.post("/students")
def Create_student(student : Student):
    return student

@app.get("/students/{student_id}")
def get_id(student_id : int):
    return {"student_id" : student_id}

@app.get("/students")
def get_student(page : int = 1):
    return {"page" : page}