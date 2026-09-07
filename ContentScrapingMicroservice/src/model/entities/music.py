from dataclasses import dataclass

@dataclass
class Music:
    title: str
    description: str
    idContentPlatform: int
    OnWhinchPlatform: bool
    musicTime: int 
    postDate: str
    thumbnail: str


    