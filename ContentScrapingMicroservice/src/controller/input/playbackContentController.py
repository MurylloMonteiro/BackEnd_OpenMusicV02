from fastapi import APIRouter, HTTPException

from pydantic import BaseModel, Field

from service.ServiceScraping.youtubeScraping.CreateYoutubeMusicLink import CreateMusicLink

PlaybackContentRoutes = APIRouter()

class PlaybackContent(BaseModel):
    idMusicContent: str = Field(pattern=r"^[A-Za-z0-9_-]{11}$")
    sourceApplication: str = Field(min_length=1, max_length=100)

@PlaybackContentRoutes.post("/play")
def Playback(playback: PlaybackContent):
    try:
        result = CreateMusicLink.createMusicLink(playback.idMusicContent)
        if not isinstance(result, dict) or not result.get("url"):
            raise HTTPException(status_code=502, detail="Não foi possível obter o link de reprodução.")
        return result
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=502, detail="Não foi possível reproduzir esta faixa no momento.") from exc







