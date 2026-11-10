from sqlalchemy import select
from sqlalchemy.orm import Session

from openMusic.model.database.music import Music
from openMusic.model.database.musicInPlaylist import MusicInPlaylist


class MusicInPlaylistRepository:
    def get_playlist_musics(self, session: Session, playlist_id: int) -> list[Music]:
        statement = (
            select(Music)
            .join(MusicInPlaylist, MusicInPlaylist.FK_music == Music.id)
            .where(MusicInPlaylist.FK_playlist == playlist_id)
            .order_by(MusicInPlaylist.id)
        )
        return list(session.scalars(statement))

    def create(self, session: Session, playlist_id: int, music_id: int) -> MusicInPlaylist:
        link = MusicInPlaylist(FK_playlist=playlist_id, FK_music=music_id)
        session.add(link)
        session.commit()
        session.refresh(link)
        return link

    def get_by_playlist_and_music(
        self, session: Session, playlist_id: int, music_id: int
    ) -> MusicInPlaylist | None:
        return session.scalars(
            select(MusicInPlaylist).where(
                MusicInPlaylist.FK_playlist == playlist_id,
                MusicInPlaylist.FK_music == music_id,
            )
        ).first()

    def get_by_id(self, session: Session, link_id: int) -> MusicInPlaylist | None:
        return session.get(MusicInPlaylist, link_id)

    def get_all(self, session: Session) -> list[MusicInPlaylist]:
        return list(session.scalars(select(MusicInPlaylist)))

    def update(self, session: Session, link_id: int, values: dict) -> MusicInPlaylist | None:
        link = self.get_by_id(session, link_id)
        if link is None:
            return None
        for key, value in values.items():
            setattr(link, key, value)
        session.commit()
        session.refresh(link)
        return link

    def delete(self, session: Session, link_id: int) -> bool:
        link = self.get_by_id(session, link_id)
        if link is None:
            return False
        session.delete(link)
        session.commit()
        return True
