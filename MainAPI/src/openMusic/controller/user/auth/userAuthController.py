

from fastapi import APIRouter 

from pydantic import BaseModel


userAuthR = APIRouter()

class userLogin(BaseModel):
    email: str
    password: str

class userResetPassword(BaseModel):
    email: str
    password: str
    newPassword: str


@userAuthR.post("/auth")
def login(userlogin: userLogin):
    return userlogin


@userAuthR.put("/auth")
def reset_password(userresetpassword: userResetPassword):
    pass

