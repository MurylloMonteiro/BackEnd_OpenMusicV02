from fastapi import APIRouter
from pydantic import BaseModel

from service.ServiceScraping.youtubeScraping.SearchYoutube import SearchYoutube as YoutubeSearchContent



SearchInputRoutes = APIRouter()

class SearchContent(BaseModel):
    searchContent: str
    requestQuantityMusics: int
    artist: str

@SearchInputRoutes.post("/search")
def searchContent(searchContent: SearchContent):
    return YoutubeSearchContent.searchMusic(searchContent.searchContent, searchContent.requestQuantityMusics)







