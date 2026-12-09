from openMusic.model.model.user import userResetPassword, userRequestRecoveryPassword

from openMusic.services.user.userService import UserService

from fastapi import APIRouter, Depends, HTTPException, status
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
    token = userService.auth_user_password_checker(userlogin=userlogin)
    if token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return {"JWT": token}


@userAuthR.post("/auth/recovery")
def user_request_recovery(userrequestrecoverypassword: userRequestRecoveryPassword):
    user_service = UserService()
    user_service.user_request_password_recovery(mail=userrequestrecoverypassword.mail)
    return {"message": "Se o e-mail estiver cadastrado, você receberá instruções de recuperação."}


@userAuthR.put("/auth")
def reset_password(userresetpassword: userResetPassword):
    user_service = UserService()
    user_service.user_recovery_password(userresetpassword=userresetpassword)
