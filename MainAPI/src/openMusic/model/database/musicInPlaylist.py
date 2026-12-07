from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import ForeignKey, UniqueConstraint

from openMusic.services.database.database import Base

from openMusic.model.database.music import Music
from openMusic.model.database.playlist import Playlist


class MusicInPlaylist(Base):
    __tablename__ = "music_in_playlist"
    __table_args__ = (
        UniqueConstraint("FK_playlist", "FK_music", name="uq_music_in_playlist_pair"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    FK_playlist: Mapped[int] = mapped_column(ForeignKey("playlist.id"))
    FK_music: Mapped[int] = mapped_column(ForeignKey("music.id"))

    # playlist: Mapped["Playlist"] = relationship(
    #     back_populates="music_in_playlist"
    # )

    # music: Mapped["Music"] = relationship(
    #     back_populates="playlist_with_music"
    # )
