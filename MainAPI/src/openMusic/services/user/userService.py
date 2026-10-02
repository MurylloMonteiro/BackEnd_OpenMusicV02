from pydantic import BaseModel
from openMusic.repository.userRepository import UserRepository
from openMusic.database.database import Database

from openMusic.services.jwt import jwtService

class UserController(BaseModel):
    name: str
    email: str
    password: str

class userService():
    
    def __init__(self):
        self.user_repository = UserRepository()
        self.database = Database()

    def create_user(self, user_controller: UserController):  
        self.database.initDb()
        
        self.user_repository.create(
            session=self.database.getSession(),
            name=user_controller.name, 
            email=user_controller.email, 
            password=user_controller.password
            )
    
    def get_all_user(self):
        self.database.initDb()
        return self.user_repository.get_all_user(session=self.database.getSession())
        
    def get_user_by_id(self, token: str):
        
        
        return self.user_repository.get_by_id(session=self.database.getSession(), userID=id) 
    
    def update_user(self):
        self.user_repository.update()
    
    def delete_user(self):
        self.user_repository.delete()
    
    