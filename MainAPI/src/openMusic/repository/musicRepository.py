from sqlalchemy import select
from sqlalchemy.orm import Session

from openMusic.model.database.music import Music


class MusicRepository:
    def create(self, session: Session, **values) -> Music:
        music = Music(**values)
        session.add(music)
        session.commit()
        session.refresh(music)
        return music

    def get_by_id(self, session: Session, music_id: int) -> Music | None:
        return session.get(Music, music_id)

    def get_by_external_id(self, session: Session, external_id: str) -> Music | None:
        return session.scalars(select(Music).where(Music.idMusic == external_id)).first()

    def get_all(self, session: Session) -> list[Music]:
        return list(session.scalars(select(Music)))

    def update(self, session: Session, music_id: int, values: dict) -> Music | None:
        music = self.get_by_id(session, music_id)
        if music is None:
            return None
        for key, value in values.items():
            setattr(music, key, value)
        session.commit()
        session.refresh(music)
        return music

    def delete(self, session: Session, music_id: int) -> bool:
        music = self.get_by_id(session, music_id)
        if music is None:
            return False
        session.delete(music)
        session.commit()
        return True
