from fastapi import FastAPI
import uvicorn

from openMusic.model.database import music, musicInPlaylist, playlist, user
from openMusic.database.database import Database

from openMusic.controller.user.crud.userCrudController import userCrudR
from openMusic.controller.user.auth.userAuthController import userAuthR

app = FastAPI()
app.include_router(userCrudR)
app.include_router(userAuthR)


def first_database_init_and_create_tables():        
    Db = Database()
    Db.initDb()
        


def Main():
    first_database_init_and_create_tables()




if __name__ == "__main__":
    Main()
    uvicorn.run("main:app", host='127.0.0.1', port=8000, reload=True)