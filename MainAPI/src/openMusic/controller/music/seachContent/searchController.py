from openMusic.services.music.searchService import SearchService
from fastapi import APIRouter 
from pydantic import BaseModel

searchContentR = APIRouter()

class SearchContent(BaseModel):
    searchContent: str
    requestQuantityMusics: int
    artist: str
    
    

@searchContentR.post("/search")
async def search_content(searchcontent: SearchContent):
    search = SearchService()
    return await search.search_content(searchcontent)


    
    
    
    