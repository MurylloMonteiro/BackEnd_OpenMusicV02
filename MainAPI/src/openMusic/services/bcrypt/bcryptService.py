#O tipo bytes no python e um tipo que representa uma sequiencia de bytes brutos(numeros de 0 a 255) em vez de texto bcrypt exige que seja o tipo bytes para pdoer fazer comparação
import bcrypt


class BcryptService():
    
    def create_hash(self, password: str) -> str:
        password_hash = bcrypt.hashpw(
            password=password.encode("utf-8"), salt=bcrypt.gensalt()
        )
        return password_hash.decode("utf-8")
    
    def check_password(self, password: str, hashPassword: str | bytes) -> bool:
        encoded_hash = (
            hashPassword.encode("utf-8")
            if isinstance(hashPassword, str)
            else hashPassword
        )
        return bcrypt.checkpw(
            password=password.encode("utf-8"), hashed_password=encoded_hash
        )
        
