from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str
    email: str
    password: str
    isEnable: bool


class UserCacheCode(BaseModel):
    mail: str
    code: int


class userResetPassword(BaseModel):
    mail: str
    code: int
    newPassword: str


class userRequestRecoveryPassword(BaseModel):
    mail: str
