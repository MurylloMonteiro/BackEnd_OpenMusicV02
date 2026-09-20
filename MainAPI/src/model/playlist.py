from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

from ..services.database.database import Base


class Playlist(Base):
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100))
    isPrivate: Mapped[str] = mapped_column(bool, default=True)
    genere: Mapped[str] = mapped_column(String(100))
    thumbnail: Mapped[str] = mapped_column(String(255))
    nameUserCreate: Mapped[str] = mapped_column(String(100))
    
    