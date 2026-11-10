from openMusic.services.music.searchService import SearchService
from fastapi import APIRouter 
from pydantic import BaseModel

searchContentR = APIRouter()
search_cache: list[dict] = []
MAX_SEARCH_CACHE_SIZE = 100

class SearchContent(BaseModel):
    searchContent: str
    requestQuantityMusics: int
    artist: str
    
    

@searchContentR.post("/search")
async def search_content(searchcontent: SearchContent):
    cache_entry = next(
        (
            item
            for item in search_cache
            if item["searchContent"] == searchcontent.searchContent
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
