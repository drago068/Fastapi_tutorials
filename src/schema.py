from pydantic import BaseModel

class postcreate(BaseModel):
    title:str
    caption:str

class postresponse(BaseModel):
    title:str
    caption:str