from fastapi import APIRouter

from pydantic import BaseModel

musicCrudR = APIRouter()

class Music():
    name: str
    idMusic: str
    genere: str
    thumbnail: str
    postTime: str
    
@musicCrudR.post("/music")
def create_music(music: Music):
    pass

@musicCrudR.get("/music")
def get_music_by_idMusic():
    pass

@musicCrudR.put("/music")
def update_music():
    pass

@musicCrudR.delete("/music")
def delete_music():
    pass
    

