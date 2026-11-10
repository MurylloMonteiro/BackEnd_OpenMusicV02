import os

os.environ.setdefault("DATABASE", "sqlite://")

import pytest
from fastapi import HTTPException, Response, status
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from openMusic.model.database.music import Music
from openMusic.model.database.musicInPlaylist import MusicInPlaylist
from openMusic.model.database.playlist import Playlist
from openMusic.model.database.user import User
from openMusic.services.database.database import Base
from openMusic.controller.playlist.crud import playlistCrudController

class _TestDatabase:
    def __init__(self, engine):
        self.session_local = sessionmaker(bind=engine)

    def get_session(self):
        return self.session_local()


def test_playlist_routes(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'playlist_routes.db'}")
    Base.metadata.create_all(engine)
    database = _TestDatabase(engine)
    monkeypatch.setattr(playlistCrudController.playlist_service, "database", database)

    session = database.get_session()
    owner = User(name="Ana", email="ana@example.com", password="hash")
    another_user = User(name="Bia", email="bia@example.com", password="hash")
    session.add_all([owner, another_user])
    session.commit()

    playlist = Playlist(
        name="Favoritas",
        isPrivate=True,
        genere="Pop",
        thumbnail="cover.jpg",
        nameUserCreate=owner.name,
    )
    empty_playlist = Playlist(
        name="Vazia",
        isPrivate=True,
        genere="Rock",
        thumbnail="",
        nameUserCreate=owner.name,
    )
    other_playlist = Playlist(
        name="Da Bia",
        isPrivate=False,
        genere="Jazz",
        thumbnail="bia.jpg",
        nameUserCreate=another_user.name,
    )
    music = Music(
        name="Canção",
        idMusic="external-1",
        genere="Pop",
        thumbnail="song.jpg",
        posTime=210,
    )
    session.add_all([playlist, empty_playlist, other_playlist, music])
    session.commit()
    session.add(MusicInPlaylist(FK_playlist=playlist.id, FK_music=music.id))
    session.commit()
    playlist_id, empty_playlist_id, music_id, owner_id = (
        playlist.id,
        empty_playlist.id,
        music.id,
        owner.id,
    )
    session.close()

    playlists = playlistCrudController.get_playlists({"sub": str(owner_id)})
    assert [item.name for item in playlists] == ["Favoritas", "Vazia"]
    assert all(item.id and item.thumbnail is not None for item in playlists)

    music_items = playlistCrudController.get_playlist_musics(playlist_id)
    assert music_items == [
        {
            "id": music_id,
            "idMusic": "external-1",
            "name": "Canção",
            "genere": "Pop",
            "thumbnail": "song.jpg",
            "posTime": 210,
            "duration": 210,
        }
    ]
    assert playlistCrudController.get_playlist_musics(empty_playlist_id) == []

    with pytest.raises(HTTPException) as missing_playlist:
        playlistCrudController.get_playlist_musics(99999)
    assert missing_playlist.value.status_code == status.HTTP_404_NOT_FOUND

    with pytest.raises(HTTPException) as missing_playlist_add:
        playlistCrudController.add_music_to_playlist(
            99999,
            playlistCrudController.AddMusicPayload(music_id=music_id),
            Response(),
        )
    assert missing_playlist_add.value.status_code == status.HTTP_404_NOT_FOUND

    with pytest.raises(HTTPException) as missing_music_add:
        playlistCrudController.add_music_to_playlist(
            empty_playlist_id,
            playlistCrudController.AddMusicPayload(music_id=99999),
            Response(),
        )
    assert missing_music_add.value.status_code == status.HTTP_404_NOT_FOUND

    created_response = Response()
    created = playlistCrudController.add_music_to_playlist(
        empty_playlist_id,
        playlistCrudController.AddMusicPayload(music_id=music_id),
        created_response,
    )
    assert created_response.status_code == status.HTTP_201_CREATED
    assert created.FK_playlist == empty_playlist_id

    existing_response = Response()
    existing = playlistCrudController.add_music_to_playlist(
        empty_playlist_id,
        playlistCrudController.AddMusicPayload(music_id=music_id),
        existing_response,
    )
    assert existing_response.status_code == status.HTTP_200_OK
    assert existing.id == created.id

    session = database.get_session()
    try:
        count = session.query(MusicInPlaylist).filter_by(
            FK_playlist=empty_playlist_id, FK_music=music_id
        ).count()
        assert count == 1
    finally:
        session.close()
    engine.dispose()
