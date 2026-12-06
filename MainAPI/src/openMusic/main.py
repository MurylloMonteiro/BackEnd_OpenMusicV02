from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from openMusic.model.database import music, musicInPlaylist, playlist, user
from openMusic.services.database.database import Database

from openMusic.controller.user.crud.userCrudController import userCrudR
from openMusic.controller.user.auth.userAuthController import userAuthR
from openMusic.controller.music.playback.playbackController import playbackContentR
from openMusic.controller.music.seachContent.searchController import searchContentR
from openMusic.controller.music.crud.musicCrudController import musicCrudR
from openMusic.controller.playlist.crud.playlistCrudController import playlistCrudR
from openMusic.controller.radio.radioController import radioR
from openMusic.services.jwt.jwtService import require_jwt

#a

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r".*",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(userCrudR)
app.include_router(userAuthR)
app.include_router(searchContentR)
app.include_router(playbackContentR)
app.include_router(radioR)
app.include_router(musicCrudR, dependencies=[Depends(require_jwt)])
app.include_router(playlistCrudR, dependencies=[Depends(require_jwt)])


def first_database_init_and_create_table():
    Db = Database()
    Db.create_tables()


def Main():
    first_database_init_and_create_table()


if __name__ == "__main__":
    Main()
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
