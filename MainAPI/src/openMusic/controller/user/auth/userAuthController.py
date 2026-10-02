from openMusic.services.user.userService import UserService

from fastapi import APIRouter 

from pydantic import BaseModel


userAuthR = APIRouter()

userService = UserService()

class userLogin(BaseModel):
    email: str
    password: str

class userResetPassword(BaseModel):
    email: str
    password: str
    newPassword: str


@userAuthR.post("/auth")
def login(userlogin: userLogin):
    try:
        return userService.auth_user_password_checker(userlogin=userlogin) 
    except Exception as err:
        return str(err)


@userAuthR.put("/auth")
def reset_password(userresetpassword: userResetPassword):
    pass

