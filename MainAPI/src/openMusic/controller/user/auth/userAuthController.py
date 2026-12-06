from openMusic.services.user.userService import UserService

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from openMusic.services.jwt.jwtService import require_jwt

from pydantic import BaseModel

userAuthR = APIRouter()

userService = UserService()


class userLogin(BaseModel):
    email: str
    password: str


class userResetPassword(BaseModel):
    email: str
    code: str
    password: str
    newPassword: str


@userAuthR.post("/auth")
def login(userlogin: userLogin):
    try:
        return JSONResponse(
            content={
                "JWT": userService.auth_user_password_checker(userlogin=userlogin)
            },
            status_code=status.HTTP_202_ACCEPTED,
        )
    except Exception as err:
        return JSONResponse(
            content={"error": err}, status_code=status.HTTP_403_FORBIDDEN
        )


@userAuthR.put("/auth", dependencies=[Depends(require_jwt)])
def reset_password(userresetpassword: userResetPassword):
    pass
