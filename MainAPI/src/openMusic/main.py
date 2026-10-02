from fastapi import FastAPI
import uvicorn

from openMusic.model.database import music, musicInPlaylist, playlist
from openMusic.model.database import user

from openMusic.database.database import Database

from openMusic.repository.userRepository import UserRepository 

from openMusic.controller.user.crud.userCrudController import userCrudR
from openMusic.controller.user.auth.userAuthController import userAuthR

app = FastAPI()

app.include_router(userCrudR)
app.include_router(userAuthR)


def main():
    Db = Database()
    Db.initDb()
    Db.getSession()
    
    

    

if __name__ == "__main__":
    main()
    uvicorn.run("main:app", host='127.0.0.1', port=8000, reload=True)