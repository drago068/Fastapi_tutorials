from fastapi import FastAPI,Request
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

app = FastAPI()
load_dotenv()

#challenge 13
@app.middleware("http")
async def middleware(request : Request, call_next):
    print("request started")

    response = await call_next(request)

    print("request finished")

    return response

@app.get("/")
def home():
    return {"message": "Hello"}

#challenge 14

app.add_middleware(
    CORSMiddleware,
    allow_origins = [ "http://localhost:3000"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

#challenge 15
@app.get("/env")
def get_env():
    api = os.getenv("API_NAME")
    return {
        "app name" : api
    }

class Department(Base):
    __tablename__ = "department"

    id = Column(Interger, primary_key = True)
    name = Column(String)