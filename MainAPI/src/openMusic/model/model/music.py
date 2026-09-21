from pydantic import BaseModel


class Music(BaseModel):
    id: int
    name: str
    idMusic: str
    genere: str
    thumbnail: str
    postTime: int