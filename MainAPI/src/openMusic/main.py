from fastapi import FastAPI
import uvicorn

from openMusic.model.database import music, musicInPlaylist, playlist, user
from openMusic.services.database.database import Database

from openMusic.controller.user.crud.userCrudController import userCrudR
from openMusic.controller.user.auth.userAuthController import userAuthR
from openMusic.controller.music.playback.playbackController import playbackContentR
from openMusic.controller.music.seachContent.searchController import searchContentR


app = FastAPI()
app.include_router(userCrudR)
app.include_router(userAuthR)
app.include_router(searchContentR)
app.include_router(playbackContentR)


def first_database_init_and_create_table():        
    Db = Database()
    Db.create_tables()
        


def Main():
    first_database_init_and_create_table()




if __name__ == "__main__":
    Main()
    uvicorn.run("main:app", host='127.0.0.1', port=8000, reload=True)