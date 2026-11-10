from openMusic.repository.playlistRepository import PlaylistRepository
from openMusic.repository.musicRepository import MusicRepository
from openMusic.repository.musicInPlaylistRepository import MusicInPlaylistRepository
from openMusic.repository.userRepository import UserRepository
from openMusic.services.database.database import Database
from sqlalchemy.exc import IntegrityError


class PlaylistService:
    def __init__(self):
        self.repository = PlaylistRepository()
        self.music_repository = MusicRepository()
        self.music_in_playlist_repository = MusicInPlaylistRepository()
        self.user_repository = UserRepository()
        self.database = Database()

    def add_music(self, playlist_id: int, music_id: int):
        session = self.database.get_session()
        try:
            playlist = self.repository.get_by_id(session, playlist_id)
            if playlist is None:
                return None, "playlist", False

            music = self.music_repository.get_by_id(session, music_id)
            if music is None:
                return None, "music", False

            existing_link = self.music_in_playlist_repository.get_by_playlist_and_music(
                session, playlist_id, music_id
            )
            if existing_link is not None:
                return existing_link, None, False

            try:
                link = self.music_in_playlist_repository.create(
                    session, playlist_id, music_id
                )
                return link, None, True
            except IntegrityError:
                session.rollback()
                existing_link = self.music_in_playlist_repository.get_by_playlist_and_music(
                    session, playlist_id, music_id
                )
                if existing_link is None:
                    raise
                return existing_link, None, False
        finally:
            session.close()

    def get_all_for_user(self, user_id: int):
        session = self.database.get_session()
        try:
            user = self.user_repository.get_by_id(session, user_id)
            if user is None:
                return []
            return self.repository.get_by_creator_name(session, user.name)
        finally:
            session.close()

    def get_musics(self, playlist_id: int):
        session = self.database.get_session()
        try:
            playlist = self.repository.get_by_id(session, playlist_id)
            if playlist is None:
                return None
            return self.music_in_playlist_repository.get_playlist_musics(
                session, playlist_id
            )
        finally:
            session.close()

    def create(self, values: dict):
        session = self.database.get_session()
        try:
            return self.repository.create(session, **values)
        finally:
            session.close()

    def remove_music(self, playlist_id: int, music_id: int):
        session = self.database.get_session()
        try:
            playlist = self.repository.get_by_id(session, playlist_id)
            if playlist is None:
                return False, "playlist"

            link = self.music_in_playlist_repository.get_by_playlist_and_music(
                session, playlist_id, music_id
            )
            if link is None:
                return False, "music"

            return self.music_in_playlist_repository.delete(session, link.id), None
        finally:
            session.close()

    def get_by_id(self, playlist_id: int):
        session = self.database.get_session()
        try:
            return self.repository.get_by_id(session, playlist_id)
        finally:
            session.close()

    def update(self, playlist_id: int, values: dict):
        session = self.database.get_session()
        try:
            return self.repository.update(session, playlist_id, values)
        finally:
            session.close()

    def delete(self, playlist_id: int):
        session = self.database.get_session()
        try:
            return self.repository.delete(session, playlist_id)
        finally:
            session.close()
