from openMusic.services.music.searchService import SearchService
from fastapi import APIRouter 
from pydantic import BaseModel, Field

searchContentR = APIRouter()
search_cache: list[dict] = []
MAX_SEARCH_CACHE_SIZE = 100

class SearchContent(BaseModel):
    searchContent: str = Field(min_length=1, max_length=300)
    requestQuantityMusics: int = Field(ge=1, le=50)
    artist: str = Field(max_length=150)
    
    

@searchContentR.post("/search")
async def search_content(searchcontent: SearchContent):
    cache_entry = next(
        (
            item
            for item in search_cache
            if item["searchContent"] == searchcontent.searchContent
            and item["requestQuantityMusics"] == searchcontent.requestQuantityMusics
            and item["artist"] == searchcontent.artist
        ),
        None,
    )
    if cache_entry is not None:
        return cache_entry["results"]

    search = SearchService()
    results = await search.search_content(searchcontent)
    search_cache.append(
        {
            "searchContent": searchcontent.searchContent,
            "requestQuantityMusics": searchcontent.requestQuantityMusics,
            "artist": searchcontent.artist,
            "results": results,
        }
    )
    if len(search_cache) > MAX_SEARCH_CACHE_SIZE:
        del search_cache[0]

    return results
