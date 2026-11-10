from openMusic.repository.musicRepository import MusicRepository
from openMusic.services.database.database import Database


class MusicService:
    def __init__(self):
        self.repository = MusicRepository()
        self.database = Database()

    def create(self, values: dict):
        session = self.database.get_session()
        try:
            return self.repository.create(session, **values)
        finally:
            session.close()

    def get_by_id(self, music_id: int):
        session = self.database.get_session()
        try:
            return self.repository.get_by_id(session, music_id)
        finally:
            session.close()

    def update(self, music_id: int, values: dict):
        session = self.database.get_session()
        try:
            return self.repository.update(session, music_id, values)
        finally:
            session.close()

    def delete(self, music_id: int):
        session = self.database.get_session()
        try:
            return self.repository.delete(session, music_id)
        finally:
            session.close()
