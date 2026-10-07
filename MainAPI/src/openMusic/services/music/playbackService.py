from pydantic import BaseModel
from dotenv import load_dotenv

import httpx
import os

class PlaybackContent(BaseModel):
    idMusicContent: str
    sourceApplication: str

class PlaybackService():
    
    def __init__(self):
        load_dotenv()
            
    async def playback_content(self, playbackcontent: PlaybackContent):
        url = str(os.environ.get("CONTENTSCRP"))+"/play"
        resp = await httpx.AsyncClient().post(
            url=url,
            json={"idMusicContent": str(playbackcontent.idMusicContent),
                  "sourceApplication": str(playbackcontent.sourceApplication)}
            )
        
        return resp.json()
        