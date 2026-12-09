import logging

from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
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

app = FastAPI()
logger = logging.getLogger(__name__)


@app.exception_handler(HTTPException)
async def http_error_handler(request: Request, exc: HTTPException):
    codes = {
        400: "BAD_REQUEST",
        401: "UNAUTHORIZED",
        403: "FORBIDDEN",
        404: "NOT_FOUND",
        409: "CONFLICT",
        422: "VALIDATION_ERROR",
        502: "UPSTREAM_ERROR",
        503: "SERVICE_UNAVAILABLE",
        504: "UPSTREAM_TIMEOUT",
    }
    message = (
        exc.detail
        if isinstance(exc.detail, str)
        else "Não foi possível processar a solicitação."
    )
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": codes.get(exc.status_code, "REQUEST_ERROR"),
                "message": message,
            }
        },
        headers=exc.headers,
    )


@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError):
    # Do not return the rejected input: it can contain passwords or tokens.
    fields = [
        {
            "field": ".".join(str(part) for part in error["loc"][1:]),
            "message": "Valor inválido.",
        }
        for error in exc.errors()
    ]
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Os dados enviados são inválidos.",
                "fields": fields,
            }
        },
    )


@app.exception_handler(Exception)
async def unexpected_error_handler(request: Request, exc: Exception):
    logger.exception(
        "Falha inesperada ao processar %s %s", request.method, request.url.path
    )
    return JSONResponse(
        status_code=500,
        content={
            "error": {
                "code": "INTERNAL_ERROR",
                "message": "Ocorreu um erro interno. Tente novamente mais tarde.",
            }
        },
    )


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
