from pydantic import BaseModel
from openMusic.repository.userRepository import UserRepository
from openMusic.services.database.database import Database
from openMusic.services.jwt.jwtService import JwtToken
from openMusic.services.bcrypt.bcryptService import BcryptService
from openMusic.services.smtp_send_mail.smtpService import smtpService


class UserCreate(BaseModel):
    name: str
    email: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str


class UserUdpate(BaseModel):
    token: str
    name: str
    password: str


class RecoveryPassword(BaseModel):
    mail: str
    code: int


class UserService:

    def __init__(self):
        self.user_repository = UserRepository()
        self.database = Database()
        self.bcryptS = BcryptService()
        self.jwttoken = JwtToken()

    def auth_user_password_checker(self, userlogin: UserLogin):
        try:
            self.database.initDb()
            userData = self.user_repository.get_by_email(
                session=self.database.getSession(), email=userlogin.email
            )
            if self.bcryptS.check_password(userlogin.password, userData.password):
                return self.jwttoken.create_access_token(userData.id)
        except Exception as err:
            raise err

    def create_user(self, user_controller: UserCreate):
        self.database.initDb()

        self.user_repository.create(
            session=self.database.getSession(),
            name=user_controller.name,
            email=user_controller.email,
            password=self.bcryptS.create_hash(user_controller.password),
        )

    def get_all_user(self):
        self.database.initDb()
        return self.user_repository.get_all_user(session=self.database.getSession())

    def get_user_by_id(self, token: str):
        self.database.initDb()
        id = self.jwttoken.remove_sub_jwt(token=token)
        user = self.user_repository.get_by_id(
            session=self.database.getSession(), userID=id
        )
        return user

    def update_user(self, userupdate: UserUdpate):
        if isinstance(userupdate, dict):
            userupdate = UserUdpate(**userupdate)
        self.database.initDb()
        user_id = self.jwttoken.remove_sub_jwt(token=userupdate.token)
        values = {"name": userupdate.name}
        if userupdate.password:
            values["password"] = self.bcryptS.create_hash(userupdate.password)
        session = self.database.getSession()
        try:
            return self.user_repository.update(session, user_id, values)
        finally:
            session.close()

    # Somente usuarios admin podem deletar usuarios
    def delete_user(self, user_id: int):
        session = self.database.getSession()
        try:
            return self.user_repository.delete(session, user_id)
        finally:
            session.close()

    def user_recovery_password():

        smtp_service = smtpService()
        smtp_service.send_mail(
            tomail="muryllomonteiro209@gmail.com",
            code=smtp_service.generate_random_code(),
        )
