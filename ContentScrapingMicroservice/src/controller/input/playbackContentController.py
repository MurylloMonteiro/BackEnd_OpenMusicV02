from fastapi import APIRouter

from pydantic import BaseModel

from service.ServiceScraping.youtubeScraping.CreateYoutubeMusicLink import CreateMusicLink

PlaybackContentRoutes = APIRouter()

class PlaybackContent(BaseModel):
    idMusicContent: str
    sourceApplication: str

@PlaybackContentRoutes.post("/play")
def Playback(playback: PlaybackContent):
    return CreateMusicLink.createMusicLink(playback.idMusicContent)







