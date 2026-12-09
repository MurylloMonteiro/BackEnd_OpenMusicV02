from pydantic import BaseModel
from fastapi import HTTPException
from openMusic.repository.userRepository import UserRepository
from openMusic.services.database.database import Database
from openMusic.services.jwt.jwtService import JwtToken
from openMusic.services.bcrypt.bcryptService import BcryptService
from openMusic.services.smtp_send_mail.smtpService import smtpService
from openMusic.model.model.user import UserCacheCode, userResetPassword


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
        self.smtp_service = smtpService()
        self.database = Database()
        self.bcryptS = BcryptService()
        self.jwttoken = JwtToken()

    def auth_user_password_checker(self, userlogin: UserLogin):
        self.database.initDb()
        session = self.database.getSession()
        try:
            user_data = self.user_repository.get_by_email(
                session=session, email=userlogin.email
            )
            if user_data is None or not self.bcryptS.check_password(
                userlogin.password, user_data.password
            ):
                return None
            return self.jwttoken.create_access_token(user_data.id)
        finally:
            session.close()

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
        user_id = token if isinstance(token, int) else self.jwttoken.remove_sub_jwt(token=token)
        session = self.database.getSession()
        try:
            return self.user_repository.get_by_id(session=session, userID=int(user_id))
        finally:
            session.close()

    def update_user(self, userupdate: UserUdpate, user_id: int | None = None):
        if isinstance(userupdate, dict):
            user_id = user_id or userupdate.get("user_id")
            userupdate = UserUdpate(**{key: value for key, value in userupdate.items() if key != "user_id"})
        self.database.initDb()
        user_id = user_id or self.jwttoken.remove_sub_jwt(token=userupdate.token)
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

    def user_request_password_recovery(self, mail: str):

        user_cache_code = UserCacheCode(
            mail=mail, code=self.smtp_service.generate_random_code()
        )

        self.user_repository.create_code_user_cache(userCacheCode=user_cache_code)

        self.smtp_service.send_mail(
            tomail=mail,
            code=user_cache_code.code,
        )

    def user_recovery_password(self, userresetpassword: userResetPassword):
        cached_code = self.user_repository.get_by_email_cache(
            mail=userresetpassword.mail
        )

        if cached_code is None or cached_code.code != userresetpassword.code:
            raise HTTPException(
                status_code=400, detail="Código de recuperação inválido ou expirado."
            )

        self.database.initDb()
        session = self.database.getSession()
        try:
            user = self.user_repository.update_password(
                session=session,
                email=userresetpassword.mail,
                password=self.bcryptS.create_hash(userresetpassword.newPassword),
            )
            if user is None:
                raise HTTPException(status_code=404, detail="Usuário não encontrado.")

            self.user_repository.delete_code_user_cache(userresetpassword.mail)
            return {"message": "Senha atualizada com sucesso."}
        finally:
            session.close()
