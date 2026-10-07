from dotenv import load_dotenv
from pydantic import BaseModel
import httpx
import os

class SearchContent(BaseModel):
    searchContent: str
    requestQuantityMusics: int
    artist: str

class SearchService():
    
    def __init__(self):
        load_dotenv()
    
    async def search_content(self, searchcontent: SearchContent):
        url = str(os.environ.get("CONTENTSCRP")+"/search")
        resp = await httpx.AsyncClient().post(
            url=url,
            json={
                "searchContent": str(searchcontent.searchContent),
                "requestQuantityMusics": int(searchcontent.requestQuantityMusics),
                "artist": str(searchcontent.artist)
            })
    
        return resp.json()
        