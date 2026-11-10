from fastapi import APIRouter , status, Header, Request, Depends
from fastapi.responses import JSONResponse
from openMusic.services.user.userService import UserService
from openMusic.services.jwt.jwtService import require_jwt
from pydantic import BaseModel

userCrudR = APIRouter()

user_servise = UserService()

class UserController(BaseModel):
    name: str
    email: str
    password: str

class UserUpdateController(BaseModel):
    name: str
    password: str = ""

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
 
 
@userCrudR.get("/user", dependencies=[Depends(require_jwt)])
def get_user_by_id(authorization: str | None = Header(default=None)):
    try:
        return user_servise.get_user_by_id(token=authorization.removeprefix("Bearer "))
    except Exception as err:
        return err

@userCrudR.put("/user", dependencies=[Depends(require_jwt)])
def update_user(payload: UserUpdateController, authorization: str | None = Header(default=None)):
    if not authorization:
        return JSONResponse(content={"status": "Unauthorized"}, status_code=status.HTTP_401_UNAUTHORIZED)
    updated = user_servise.update_user({"token": authorization.removeprefix("Bearer "), **payload.model_dump()})
    if updated is None:
        return JSONResponse(content={"status": "User not found"}, status_code=status.HTTP_404_NOT_FOUND)
    return {"status": "User updated"}
    
@userCrudR.delete("/user", dependencies=[Depends(require_jwt)])
def delete_user(user_id: int, authorization: str | None = Header(default=None)):
    if not authorization:
        return JSONResponse(content={"status": "Unauthorized"}, status_code=status.HTTP_401_UNAUTHORIZED)
    deleted = user_servise.delete_user(user_id)
    if not deleted:
        return JSONResponse(content={"status": "User not found"}, status_code=status.HTTP_404_NOT_FOUND)
    return {"status": "User deleted"}

    
