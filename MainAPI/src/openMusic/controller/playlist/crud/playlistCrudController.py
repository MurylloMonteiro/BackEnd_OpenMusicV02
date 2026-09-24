from fastapi import APIRouter 

from pydantic import BaseModel

playlistCrudR = APIRouter()

class Playlist():
    name: str
    isPrivate: bool 
    genere: str
    thumbnail: str
    name_user_create: str
    
    
@playlistCrudR.post("/playlist")
def create_playlist():
    pass

@playlistCrudR.get("/playlist")
def get_playlist_by_id():
    pass

@playlistCrudR.put("/playlist")
def update_playlist():
    pass

@playlistCrudR.delete("/playlist")
def delete_playlist():
    pass

