import os
from pathlib import Path

import httpx
from dotenv import load_dotenv
from fastapi import HTTPException
from pydantic import BaseModel


class PlaybackContent(BaseModel):
    idMusicContent: str
    sourceApplication: str


class PlaybackService:
    def __init__(self):
        load_dotenv(Path(__file__).resolve().parents[4] / ".env")

    async def playback_content(self, playbackcontent: PlaybackContent):
        base_url = os.environ.get("CONTENTSCRP")
        if not base_url:
            raise HTTPException(
                status_code=503,
                detail="O serviço de reprodução não está configurado.",
            )

        try:
            async with httpx.AsyncClient(timeout=45.0) as client:
                response = await client.post(
                    f"{base_url.rstrip('/')}/play",
                    json={
                        "idMusicContent": playbackcontent.idMusicContent,
                        "sourceApplication": playbackcontent.sourceApplication,
                    },
                )
                response.raise_for_status()
                return response.json()
        except httpx.ConnectError as exc:
            raise HTTPException(
                status_code=503,
                detail="O serviço de reprodução não está disponível.",
            ) from exc
        except httpx.TimeoutException as exc:
            raise HTTPException(
                status_code=504,
                detail="O serviço de reprodução demorou para responder.",
            ) from exc
        except httpx.HTTPStatusError as exc:
            raise HTTPException(
                status_code=502,
                detail="O serviço de reprodução não conseguiu resolver esta faixa.",
            ) from exc
        except httpx.RequestError as exc:
            raise HTTPException(
                status_code=502,
                detail="Não foi possível consultar o serviço de reprodução.",
            ) from exc
        except ValueError as exc:
            raise HTTPException(
                status_code=502,
                detail="O serviço de reprodução retornou uma resposta inválida.",
            ) from exc
