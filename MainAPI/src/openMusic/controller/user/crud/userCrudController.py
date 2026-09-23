from fastapi import APIRouter 

from pydantic import BaseModel

userCrudR = APIRouter()

class UserController(BaseModel):
    name: str
    email: str
    password: str


@userCrudR.post("/user")
def create_user(ucontroller: UserController):
    pass

#Pegar o usuario por id 
@userCrudR.get("/user")
def get_user_by_id():
    pass


@userCrudR.put("/user")
def update_user():
    pass

@userCrudR.delete("/user")
def delete_user():
    pass

    