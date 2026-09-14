from pydantic import BaseModel 


class SearchOutputControllerDTO(BaseModel):
    title: str
    descrition: str
    contentId: str
    onWhinchPlatform: bool
    musicTime: int
    postDate: str
    thumbnail: str