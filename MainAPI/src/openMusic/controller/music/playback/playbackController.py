from fastapi import APIRouter
from pydantic import BaseModel
from openMusic.services.music.playbackService import PlaybackService


playbackContentR = APIRouter()


class PlaybackContent(BaseModel):
    idMusicContent: str
    sourceApplication: str
    
    
@playbackContentR.post("/play")
async def playback(playbackcontent: PlaybackContent):
    playback = PlaybackService()
    return await playback.playback_content(playbackcontent)

