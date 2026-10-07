from fastapi import APIRouter , status, Header, Request
from fastapi.responses import JSONResponse
from openMusic.services.user.userService import UserService
from pydantic import BaseModel

userCrudR = APIRouter()

user_servise = UserService()

class UserController(BaseModel):
    name: str
    email: str
    password: str

@userCrudR.post("/user")
def create_user(ucontroller: UserController):
    try:
        user_servise.create_user(ucontroller)
        return JSONResponse(
            content={"status": "User created"},
            status_code=status.HTTP_201_CREATED
        )
    except Exception as err : 
        return JSONResponse(
            content={"status": "User not created"},
            status_code=status.HTTP_404_NOT_FOUND
        )
 
 
@userCrudR.get("/user")
def get_user_by_id(authorization: str | None = Header(default=None)):
    try:
        return user_servise.get_user_by_id(token=authorization.removeprefix("Bearer "))
    except Exception as err:
        return err

@userCrudR.put("/user")
def update_user():
    user_servise.update_user()
    
@userCrudR.delete("/user")
def delete_user():
    user_servise.delete_user()

    