from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel

from openMusic.services.music.musicService import MusicService

musicCrudR = APIRouter()
music_service = MusicService()


class MusicPayload(BaseModel):
    name: str
    idMusic: str
    genere: str
    thumbnail: str = ""
    posTime: int = 0


@musicCrudR.post("/music", status_code=status.HTTP_201_CREATED)
def create_music(music: MusicPayload):
    return music_service.create(music.model_dump())


@musicCrudR.get("/music/{music_id}")
def get_music_by_id(music_id: int):
    result = music_service.get_by_id(music_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Music not found")
    return result


@musicCrudR.put("/music/{music_id}")
def update_music(music_id: int, music: MusicPayload):
    result = music_service.update(music_id, music.model_dump(exclude_unset=True))
    if result is None:
        raise HTTPException(status_code=404, detail="Music not found")
    return result


@musicCrudR.delete("/music/{music_id}")
def delete_music(music_id: int):
    if not music_service.delete(music_id):
        raise HTTPException(status_code=404, detail="Music not found")
    return {"status": "Music deleted"}
