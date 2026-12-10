from fastapi import APIRouter, Depends, HTTPException, Response, status
from pydantic import BaseModel

from openMusic.services.playlist.playlistService import PlaylistService
from openMusic.services.jwt.jwtService import require_jwt

playlistCrudR = APIRouter()
playlist_service = PlaylistService()


class PlaylistPayload(BaseModel):
    name: str
    isPrivate: bool = True
    genere: str
    thumbnail: str = ""
    nameUserCreate: str


class PlaylistUpdatePayload(BaseModel):
    name: str | None = None
    isPrivate: bool | None = None
    genere: str | None = None
    thumbnail: str | None = None
    nameUserCreate: str | None = None


class AddMusicPayload(BaseModel):
    music_id: int


@playlistCrudR.post("/playlist", status_code=status.HTTP_201_CREATED)
def create_playlist(playlist: PlaylistPayload):
    return playlist_service.create(playlist.model_dump())


@playlistCrudR.get("/playlist")
def get_playlists(current_user: dict = Depends(require_jwt)):
    return playlist_service.get_all_for_user(int(current_user["sub"]))


@playlistCrudR.get("/playlist/{playlist_id}")
def get_playlist_by_id(playlist_id: int):
    result = playlist_service.get_by_id(playlist_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Playlist not found")
    return result


@playlistCrudR.get("/playlist/{playlist_id}/music")
def get_playlist_musics(playlist_id: int):
    result = playlist_service.get_musics(playlist_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Playlist not found")
    return [
        {
            "id": music.id,
            "idMusic": music.idMusic,
            "name": music.name,
            "genere": music.genere,
            "thumbnail": music.thumbnail,
            "posTime": music.posTime,
            "duration": music.posTime,
        }
        for music in result
    ]


@playlistCrudR.post("/playlist/{playlist_id}/music")
def add_music_to_playlist(
    playlist_id: int, payload: AddMusicPayload, response: Response
):
    result, missing, created = playlist_service.add_music(playlist_id, payload.music_id)
    if missing == "playlist":
        raise HTTPException(status_code=404, detail="Playlist not found")
    if missing == "music":
        raise HTTPException(status_code=404, detail="Music not found")
    response.status_code = status.HTTP_201_CREATED if created else status.HTTP_200_OK
    return result


@playlistCrudR.delete("/playlist/{playlist_id}/music/{music_id}")
def remove_music_from_playlist(playlist_id: int, music_id: int):
    removed, missing = playlist_service.remove_music(playlist_id, music_id)
    if missing == "playlist":
        raise HTTPException(status_code=404, detail="Playlist not found")
    if missing == "music":
        raise HTTPException(status_code=404, detail="Music is not in this playlist")
    if not removed:
        raise HTTPException(status_code=404, detail="Music is not in this playlist")
    return {"status": "Music removed from playlist"}


@playlistCrudR.put("/playlist/{playlist_id}")
def update_playlist(playlist_id: int, playlist: PlaylistUpdatePayload):
    values = playlist.model_dump(exclude_unset=True)
    if not values:
        raise HTTPException(status_code=400, detail="No playlist fields provided")
    result = playlist_service.update(playlist_id, values)
    if result is None:
        raise HTTPException(status_code=404, detail="Playlist not found")
    return result


@playlistCrudR.delete("/playlist/{playlist_id}")
def delete_playlist(playlist_id: int):
    if not playlist_service.delete(playlist_id):
        raise HTTPException(status_code=404, detail="Playlist not found")
    return {"status": "Playlist deleted"}
