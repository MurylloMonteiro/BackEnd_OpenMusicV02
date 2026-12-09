import re

import yt_dlp

from ..ICreateMusicLink import ICreateMusicLink

class CreateMusicLink(ICreateMusicLink):

    def createMusicLink(IdMusic):
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", IdMusic):
            raise ValueError("Invalid YouTube video ID")

        ydl_opts = {
            "quiet": True,
            "no_warnings": True,
            "noplaylist": True,
            "format": "bestaudio/best",
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(
                f"https://www.youtube.com/watch?v={IdMusic}", download=False
            )

        if not isinstance(info, dict) or not info.get("url"):
            raise ValueError("No playable audio format was returned")

        # Return only the playback metadata the API client needs. In particular,
        # do not expose yt-dlp's complete extractor result to the frontend.
        return {
            "id": info.get("id"),
            "title": info.get("title"),
            "url": info["url"],
            "webpage_url": info.get("webpage_url"),
            "thumbnail": info.get("thumbnail"),
            "duration": info.get("duration"),
            "ext": info.get("ext"),
        }
