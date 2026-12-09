from fastapi import APIRouter, status, Depends, HTTPException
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

@userCrudR.post("/user", status_code=status.HTTP_201_CREATED)
def create_user(ucontroller: UserController):
    user_servise.create_user(ucontroller)
    return {"message": "Usuário criado com sucesso."}
 
 
@userCrudR.get("/user")
def get_user_by_id(current_user: dict = Depends(require_jwt)):
    user = user_servise.get_user_by_id(int(current_user["sub"]))
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuário não encontrado.")
    return {"id": user.id, "name": user.name, "email": user.email, "isEnable": user.isEnable}

@userCrudR.put("/user")
def update_user(payload: UserUpdateController, current_user: dict = Depends(require_jwt)):
    updated = user_servise.update_user(
        {"token": "", "name": payload.name, "password": payload.password},
        user_id=int(current_user["sub"]),
    )
    if updated is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuário não encontrado.")
    return {"message": "Usuário atualizado com sucesso."}
    
@userCrudR.delete("/user")
def delete_user(current_user: dict = Depends(require_jwt)):
    deleted = user_servise.delete_user(int(current_user["sub"]))
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuário não encontrado.")
    return {"message": "Usuário excluído com sucesso."}

    
