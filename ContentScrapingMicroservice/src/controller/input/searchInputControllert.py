from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from service.ServiceScraping.youtubeScraping.SearchYoutube import SearchYoutube as YoutubeSearchContent



SearchInputRoutes = APIRouter()

class SearchContent(BaseModel):
    searchContent: str = Field(min_length=1, max_length=300)
    requestQuantityMusics: int = Field(ge=1, le=50)
    artist: str = Field(max_length=150)

@SearchInputRoutes.post("/search")
def searchContent(searchContent: SearchContent):
    try:
        return YoutubeSearchContent.searchMusic(searchContent.searchContent, searchContent.requestQuantityMusics)
    except Exception as exc:
        raise HTTPException(status_code=502, detail="Não foi possível buscar músicas no momento.") from exc







