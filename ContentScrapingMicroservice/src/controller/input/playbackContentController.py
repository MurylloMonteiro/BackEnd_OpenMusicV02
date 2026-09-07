from fastapi import APIRouter

from pydantic import BaseModel

PlaybackContentRoutes = APIRouter()

class PlaybackContent(BaseModel):
    idMusicContent: str
    sourceApplication: str

@PlaybackContentRoutes.post("/play")
def Playback(playback: PlaybackContent):
    
    return {playback.idMusicContent}







