from openMusic.model.model.user import userResetPassword, userRequestRecoveryPassword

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


# auth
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
            content={"error": str(err)}, status_code=status.HTTP_403_FORBIDDEN
        )


@userAuthR.post("/auth/recovery")
def user_request_recovery(userrequestrecoverypassword: userRequestRecoveryPassword):
    user_service = UserService()
    user_service.user_request_password_recovery(mail=userrequestrecoverypassword.mail)


@userAuthR.put("/auth")
def reset_password(userresetpassword: userResetPassword):
    user_service = UserService()
    user_service.user_recovery_password(userresetpassword=userresetpassword)
