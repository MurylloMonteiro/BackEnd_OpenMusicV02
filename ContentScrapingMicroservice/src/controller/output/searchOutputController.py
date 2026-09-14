from pydantic import BaseModel

from .searchOutputControllerDTO import SearchOutputControllerDTO



class ReturnSearchScraping(BaseModel):
    id: str 
    thumbnails: str 
    title: str
    channel: str
    duration: str
    views: str
    publish_time:  str

    
    


    

    