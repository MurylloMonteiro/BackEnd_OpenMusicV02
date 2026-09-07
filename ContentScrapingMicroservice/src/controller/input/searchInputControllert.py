from fastapi import APIRouter

from pydantic import BaseModel

SearchInputRoutes = APIRouter()

class SearchContent(BaseModel):
    searchContent: str
    artist: str

@SearchInputRoutes.post("/search")
def searchContent(searchContent: SearchContent):
    
    return {searchContent.searchContent}







