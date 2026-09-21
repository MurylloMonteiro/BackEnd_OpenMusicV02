from pydantic import BaseModel



class MusicInPlaylist(BaseModel):
    id: int
    FK_playlist: int
    FK_music: int
    
    
    