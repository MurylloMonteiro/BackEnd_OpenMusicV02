import jwt
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

from dotenv import load_dotenv
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

load_dotenv(Path(__file__).resolve().parents[4] / ".env")

bearer_scheme = HTTPBearer(auto_error=False)


def require_jwt(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
):
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token Bearer obrigatório",
            headers={"WWW-Authenticate": "Bearer"},
        )

    payload = JwtToken().decode_access_token(credentials.credentials)
    if not isinstance(payload, dict) or not payload.get("sub"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido ou expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return payload

class JwtToken():

    def create_access_token(self, sub: str): 
        try:
            
            data = {
                "sub": str(sub),
                "iss": "MainAPI",
                "role": "user",
            }
            
            to_endode = data.copy()
                    
            to_endode.update({"exp": datetime.now(timezone.utc) + timedelta(hours=500)})
            return jwt.encode(
                to_endode,
                os.environ.get("JWT_SECRET_KEY"),
                algorithm=os.environ.get("JWT_ALGORITHM", "HS256"),
            )
        except:
            raise "JWT not create"

    def decode_access_token(self, token: str): 
        try:
            payload = jwt.decode(
                token,
                os.environ.get("JWT_SECRET_KEY"),
                algorithms=[os.environ.get("JWT_ALGORITHM", "HS256")],
            )
            return payload
        except Exception as err: 
            return err

    def remove_sub_jwt(self, token: str):  
        try:
            token = self.decode_access_token(token=token)      
            return token['sub']
        except Exception as err:
            return err

    

