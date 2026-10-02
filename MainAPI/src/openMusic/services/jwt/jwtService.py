import jwt
from datetime import datetime, timedelta, timezone

import os

from dotenv import load_dotenv

load_dotenv()

class JwtToken():

    def create_access_token(self, data: dict): 
        try:
            to_endode = data.copy()
                    
            to_endode.update({"exp": datetime.now(timezone.utc) + timedelta(hours=500)})
            return jwt.encode(to_endode, os.environ.get("JWT_SECRET_KEY"), algorithm=os.environ.get("JWT_ALGORITHM"))
        except:
            raise "JWT not create"

    def decode_access_token(self, token: str): 
        try:
            payload = jwt.decode(token, os.environ.get("JWT_SECRET_KEY"), algorithms=os.environ.get("JWT_ALGORITHM"))
            return payload
        except: 
            raise "Invalid token"

    def remove_sub_jwt(self, token: str):  
        try:
            token = self.decode_access_token(token=token)        
            return token["sub"]
        except:
            raise "Sub not removed"

    
    
    
# jwttoken = JwtToken()

# token = {
#     "sub": "5",
#     "role": "user",
#     "iss": "mainApi"
# }

# createdtoked = jwttoken.create_access_token(token)

# print("DECODE : ", jwttoken.remove_sub_jwt(createdtoked))

