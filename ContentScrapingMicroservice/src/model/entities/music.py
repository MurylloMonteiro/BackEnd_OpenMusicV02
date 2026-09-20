from pydantic import BaseModel


class Music(BaseModel):
    title: str
    description: str
    idContentPlatform: int
    OnWhinchPlatform: bool
    musicTime: int 
    postDate: str
    thumbnail: str 


    