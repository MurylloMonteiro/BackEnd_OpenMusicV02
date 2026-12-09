import os
from pathlib import Path
from urllib.parse import quote

import httpx
from dotenv import load_dotenv
from fastapi import HTTPException


class RadioService:
    def __init__(self):
        load_dotenv(Path(__file__).resolve().parents[4] / ".env")
        self.base_url = os.environ.get(
            "RADIO_BROWSER_API_URL", "https://de1.api.radio-browser.info"
        ).rstrip("/")

    async def _get(self, path: str, params: dict | None = None):
        try:
            async with httpx.AsyncClient(
                timeout=15.0,
                headers={"User-Agent": "OpenMusicV02/1.0 (radio catalog)"},
            ) as client:
                response = await client.get(f"{self.base_url}{path}", params=params)
                response.raise_for_status()
                return response.json()
        except httpx.ConnectError as exc:
            raise HTTPException(
                status_code=503,
                detail="O serviço Radio Browser não está disponível.",
            ) from exc
        except httpx.TimeoutException as exc:
            raise HTTPException(
                status_code=504,
                detail="O serviço Radio Browser demorou para responder.",
            ) from exc
        except httpx.HTTPStatusError as exc:
            raise HTTPException(
                status_code=502,
                detail="O serviço Radio Browser retornou um erro.",
            ) from exc
        except httpx.HTTPError as exc:
            raise HTTPException(
                status_code=502,
                detail="Não foi possível consultar o serviço Radio Browser.",
            ) from exc
        except (ValueError, TypeError) as exc:
            raise HTTPException(
                status_code=502,
                detail="O serviço Radio Browser retornou uma resposta inválida.",
            ) from exc

    async def search_stations(self, filters: dict):
        params = {key: value for key, value in filters.items() if value is not None}
        return await self._get("/json/stations/search", params=params)

    async def get_countries(self, country_filter: str | None = None):
        path = "/json/countries"
        if country_filter:
            path += f"/{quote(country_filter, safe='')}"
        return await self._get(path)

    async def get_languages(self, language_filter: str | None = None):
        path = "/json/languages"
        if language_filter:
            path += f"/{quote(language_filter, safe='')}"
        return await self._get(path)

    async def get_tags(self, tag_filter: str | None = None):
        path = "/json/tags"
        if tag_filter:
            path += f"/{quote(tag_filter, safe='')}"
        return await self._get(path)

    async def get_top_stations(self, limit: int):
        return await self._get(f"/json/stations/topclick/{limit}")

    async def get_station(self, station_uuid: str):
        stations = await self._get(
            f"/json/stations/byuuid/{quote(station_uuid, safe='')}"
        )
        if not stations:
            raise HTTPException(status_code=404, detail="Estação de rádio não encontrada")
        return stations[0]

    async def play_station(self, station_uuid: str):
        result = await self._get(f"/json/url/{quote(station_uuid, safe='')}")
        if not result or str(result.get("ok", "true")).lower() == "false":
            raise HTTPException(status_code=404, detail="Não foi possível obter o stream da estação")
        return result
