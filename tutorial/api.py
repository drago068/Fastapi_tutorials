from fastapi import FastAPI,status,HTTPException
from pydantic import BaseModel,Field

app = FastAPI(title="hello")

@app.get("/abi")
def root():
    return {"message":"Hello"}

@app.get("/users/{user_id}")
def get_user(user_id:int):
    return {"user_id":user_id, "type": str(type(user_id))}

@app.get("/search")
def search(q:str, page: int = 1, limit:int=10):
    return {"word":q, "page": page, "limit":limit}

class CreateUser(BaseModel):
    name : str = Field(min_length = 2, max_length = 50)
    age : int = Field(ge = 0)
    Salary : float = Field(gt = 0)

@app.post("/create_user")
def create_user(payload : CreateUser):
    return {"create": True, "users": payload.model_dump()}

#creating Http result

@app.post("/item", status_code=status.HTTP_201_CREATED)
def items():
    return {"created" : True}

DB = {1:"abi",2:"bala"}

@app.get("/user/db/{user_id}")
def user_from_db(user_id : int):
    if user_id not in DB:
        raise HTTPException(status_code=404, detail="user not found")
    return {"id":user_id, "name":DB[user_id]}