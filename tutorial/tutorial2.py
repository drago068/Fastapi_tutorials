from fastapi import FastAPI,status,HTTPException,Depends
from pydantic import BaseModel,Field

app = FastAPI()

#challenge 6
class Users(BaseModel):
    id : int
    username : str
    email : str
    password : str

class UserResponse(BaseModel):
    id : int
    username: str
    email : str

@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id : int):
    return {
        "id": 1,
        "username": "Abishek",
        "email": "abi@gmail.com",
        "password": "secret123"
    }

#challenge 7

class Student(BaseModel):
    name : str = Field(min_length = 3 ,max_length=20)
    age : int = Field(gt = 0, lt = 30)
    department : str

@app.post("/students", status_code = status.HTTP_201_CREATED)
def create_student(student : Student):
    return {"message":"student_created"}

#challenge 8

@app.get("/student/{student_id}")
def get_student(student_id :int):
    if student_id != 1:
        raise HTTPException(
            status_code = 404,
            detail = "student not found"
        )
    return {"student_id":student_id}

#challenge 9
def get_message():
    return "Hello from message"

@app.get("/")
def get_depend(dp = Depends(get_message)):
    return dp

#challenge 10
def get_user():
    return "abishek"

def get_role():
    return "admin"

@app.get("/portfolio")
def get_details(
    user = Depends(get_user),
    role = Depends(get_role) ):
    return {
        "user" : user,
        "role" : role
    }

#challenge 11
def get_db():
    return "Data Base Connected"

@app.get("/user")
def get_user(db = Depends(get_db)):
    return {
        "statur" : "success",
        "db" : db
    }

#challenge 12
@app.get("/document/{document_id}")
def get_document(document_id : int):
    if document_id != 1:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail="document_id not found"
        )
    return {
        "document_id" : document_id,
        "title" : "FastAPI Notes"
    }