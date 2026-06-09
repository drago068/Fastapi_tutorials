from fastapi import FastAPI
from pydantic import BaseModel,Field

app = FastAPI()

# challenge 1
@app.get("/")
def greet():
    return {"message": "Home Page"}

@app.get("/contact")
def contact():
    return {"message":"contact page"}

#challenge 2

@app.get("/user/{user_id}")
def get_userid(user_id : int):
    return {"User id": user_id}

@app.get("/products/{product_id}")
def get_productid(product_id : int):
    return {"Product id": product_id}

#challenge 3
@app.get("/search")
def get_query(q : str):
    return {"query" : q}

@app.get("/product")
def get_productpage(p: int):
    return {"page": p}

#challenge 4
class Book(BaseModel):
    title : str
    author : str
    price : int

@app.post("/book")
def create_book(book : Book):
    return student

#challenge 5
class User(BaseModel):
    name : str = Field(min_length = 3, max_length = 20)
    age : int = Field(gt = 0, lt = 120)

@app.post("/users")
def get_user(user : User):
    return user

