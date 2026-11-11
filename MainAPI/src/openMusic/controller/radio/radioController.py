from fastapi import APIRouter, Query

from openMusic.services.radio.radioService import RadioService


radioR = APIRouter()
radio_service = RadioService()
radio_search_cache: list[dict] = []
MAX_RADIO_SEARCH_CACHE_SIZE = 100
radio_top_stations_cache: list[dict] = []
MAX_RADIO_TOP_STATIONS_CACHE_SIZE = 100


@radioR.get("/radio/stations")
async def search_radio_stations(
    name: str | None = None,
    country: str | None = None,
    countrycode: str | None = None,
    language: str | None = None,
    tag: str | None = None,
    codec: str | None = None,
    order: str = "name",
    reverse: bool = False,
    hidebroken: bool = True,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
):
    search_params = {
        "name": name,
        "country": country,
        "countrycode": countrycode,
        "language": language,
        "tag": tag,
        "codec": codec,
        "order": order,
        "reverse": reverse,
        "hidebroken": hidebroken,
        "offset": offset,
        "limit": limit,
    }
    cache_entry = next(
        (item for item in radio_search_cache if item["params"] == search_params),
        None,
    )
    if cache_entry is not None:
        return cache_entry["results"]

    results = await radio_service.search_stations(search_params)
    radio_search_cache.append({"params": search_params, "results": results})
    if len(radio_search_cache) > MAX_RADIO_SEARCH_CACHE_SIZE:
        del radio_search_cache[0]

    return results


@radioR.get("/radio/countries")
async def get_radio_countries(country_filter: str | None = None):
    return await radio_service.get_countries(country_filter)


@radioR.get("/radio/languages")
async def get_radio_languages(language_filter: str | None = None):
    return await radio_service.get_languages(language_filter)


@radioR.get("/radio/tags")
async def get_radio_tags(tag_filter: str | None = None):
    return await radio_service.get_tags(tag_filter)


@radioR.get("/radio/stations/top")
async def get_top_radio_stations(
    limit: int = Query(default=50, ge=1, le=100)
):
    cache_entry = next(
        (item for item in radio_top_stations_cache if item["limit"] == limit),
        None,
    )
    if cache_entry is not None:
        return cache_entry["results"]

    results = await radio_service.get_top_stations(limit)
    radio_top_stations_cache.append({"limit": limit, "results": results})
    if len(radio_top_stations_cache) > MAX_RADIO_TOP_STATIONS_CACHE_SIZE:
        del radio_top_stations_cache[0]

    return results


@radioR.get("/radio/stations/by-uuid/{station_uuid}")
async def get_radio_station(station_uuid: str):
    return await radio_service.get_station(station_uuid)


@radioR.post("/radio/stations/{station_uuid}/play")
async def play_radio_station(station_uuid: str):
    return await radio_service.play_station(station_uuid)
