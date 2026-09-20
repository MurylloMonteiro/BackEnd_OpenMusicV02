from pydantic import BaseModel



class Playlist(BaseModel):
    id: int
    name: str
    isPrivate: bool
    genere: str
    thumbnail: str
    name_usr_create: str
    