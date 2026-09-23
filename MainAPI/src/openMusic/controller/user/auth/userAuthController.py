from fastapi import APIRouter 

from pydantic import BaseModel


userAuthR = APIRouter()

class userLogin(BaseModel):
    email: str
    password: str


@userAuthR.post("/auth")
def login(userlogin: userLogin):
    return userlogin


