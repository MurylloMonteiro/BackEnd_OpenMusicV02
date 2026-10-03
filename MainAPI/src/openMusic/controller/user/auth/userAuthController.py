from openMusic.services.user.userService import UserService

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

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
        return JSONResponse(
            content={"JWT": userService.auth_user_password_checker(userlogin=userlogin)},
            status_code=status.HTTP_202_ACCEPTED
        )
    except Exception as err:
        return JSONResponse(
            content={"error": err},
            status_code=status.HTTP_403_FORBIDDEN
        )


@userAuthR.put("/auth")
def reset_password(userresetpassword: userResetPassword):
    pass

