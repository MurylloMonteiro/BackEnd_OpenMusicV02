from pydantic import BaseModel
from openMusic.repository.userRepository import UserRepository
from openMusic.database.database import Database
from openMusic.services.jwt import jwtService
from openMusic.services.bcrypt.bcryptService import BcryptService
class UserController(BaseModel):
    name: str
    email: str
    password: str


class userLogin(BaseModel):
    email: str
    password: str


class UserService():
    
    def __init__(self):
        self.user_repository = UserRepository()
        self.database = Database()
        self.bcryptS = BcryptService()
        
    def auth_user_password_checker(self, userlogin: userLogin):
        try:
            self.database.initDb()
        
            userPassword = self.user_repository.get_by_email(session=self.database.getSession(), email=userlogin.email)
            
        
            if self.bcryptS.check_password(userlogin.password, userPassword.password):
                return True
            return False
        except Exception as err :
            raise err
        
        
    def create_user(self, user_controller: UserController):  
        self.database.initDb()
           
        self.user_repository.create(
            session=self.database.getSession(),
            name=user_controller.name, 
            email=user_controller.email, 
            password=self.bcryptS.create_hash(user_controller.password)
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
    
    