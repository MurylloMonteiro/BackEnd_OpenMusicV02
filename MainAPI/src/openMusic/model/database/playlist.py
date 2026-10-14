from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

from openMusic.services.database.database import Base


class Playlist(Base):
    __tablename__ = "playlist" 
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100))
    isPrivate: Mapped[bool] = mapped_column(default=True)
    genere: Mapped[str] = mapped_column(String(100))
    thumbnail: Mapped[str] = mapped_column(String(255))
    nameUserCreate: Mapped[str] = mapped_column(String(100))
    
    