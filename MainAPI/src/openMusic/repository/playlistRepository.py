from sqlalchemy import select
from sqlalchemy.orm import Session

from openMusic.model.database.playlist import Playlist


class PlaylistRepository:
    def create(self, session: Session, **values) -> Playlist:
        playlist = Playlist(**values)
        session.add(playlist)
        session.commit()
        session.refresh(playlist)
        return playlist

    def get_by_id(self, session: Session, playlist_id: int) -> Playlist | None:
        return session.get(Playlist, playlist_id)

    def get_all(self, session: Session) -> list[Playlist]:
        return list(session.scalars(select(Playlist)))

    def get_by_creator_name(self, session: Session, creator_name: str) -> list[Playlist]:
        statement = select(Playlist).where(Playlist.nameUserCreate == creator_name)
        return list(session.scalars(statement))

    def update(self, session: Session, playlist_id: int, values: dict) -> Playlist | None:
        playlist = self.get_by_id(session, playlist_id)
        if playlist is None:
            return None
        for key, value in values.items():
            setattr(playlist, key, value)
        session.commit()
        session.refresh(playlist)
        return playlist

    def delete(self, session: Session, playlist_id: int) -> bool:
        playlist = self.get_by_id(session, playlist_id)
        if playlist is None:
            return False
        session.delete(playlist)
        session.commit()
        return True
