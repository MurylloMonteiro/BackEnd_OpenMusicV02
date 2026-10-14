from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import ForeignKey

from openMusic.services.database.database import Base

from .music import Music
from .playlist import Playlist


class MusicInPlaylist(Base):
    __tablename__ = "music_in_playlist"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    FK_playlist: Mapped[int] = mapped_column(ForeignKey("playlist.id"))
    FK_music: Mapped[int] = mapped_column(ForeignKey("music.id"))

    # playlist: Mapped["Playlist"] = relationship(
    #     back_populates="music_in_playlist"
    # )

    # music: Mapped["Music"] = relationship(
    #     back_populates="playlist_with_music"
    # )