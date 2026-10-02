from fastapi import APIRouter , status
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
            content={"status": "created"},
            status_code=status.HTTP_201_CREATED
        )
    except Exception as err : 
        return JSONResponse(
            content={"status": "User not created"},
            status_code=status.HTTP_404_NOT_FOUND
        )
 
 
#Pegar o usuario pelo sub do token do jwt
@userCrudR.get("/user/{token}")
def get_user_by_id(token: int):
    try:
        return user_servise.get_user_by_id(id=token)
    except:
        return 

@userCrudR.put("/user")
def update_user():
    user_servise.update_user()
    
@userCrudR.delete("/user")
def delete_user():
    user_servise.delete_user()

    