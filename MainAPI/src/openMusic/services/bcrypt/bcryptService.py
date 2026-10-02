#O tipo bytes no python e um tipo que representa uma sequiencia de bytes brutos(numeros de 0 a 255) em vez de texto bcrypt exige que seja o tipo bytes para pdoer fazer comparação
import bcrypt


class BcryptService():
    
    def create_hash(self, password: str) -> bytes:
        return bcrypt.hashpw(password=password.encode("utf-8"), salt=bcrypt.gensalt())
    
    def check_password(self, password: bytes, hashPassword: bytes) -> bool:
        return bcrypt.checkpw(password=bytes(password, "utf-8"), hashed_password=hashPassword)
        