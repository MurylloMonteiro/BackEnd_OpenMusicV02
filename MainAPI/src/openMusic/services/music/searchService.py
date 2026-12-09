from dotenv import load_dotenv
from pydantic import BaseModel
from pathlib import Path
from fastapi import HTTPException
import httpx
import os

class SearchContent(BaseModel):
    searchContent: str
    requestQuantityMusics: int
    artist: str

class SearchService():
    
    def __init__(self):
        # Resolve the configuration relative to this file, not the shell's cwd.
        load_dotenv(Path(__file__).resolve().parents[4] / ".env")
    
    async def search_content(self, searchcontent: SearchContent):
        base_url = os.environ.get("CONTENTSCRP")
        if not base_url:
            raise HTTPException(
                status_code=503,
                detail="O serviço de busca de músicas não está configurado.",
            )

        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                resp = await client.post(
                    f"{base_url.rstrip('/')}/search",
                    json={
                        "searchContent": searchcontent.searchContent,
                        "requestQuantityMusics": searchcontent.requestQuantityMusics,
                        "artist": searchcontent.artist,
                    },
                )
                resp.raise_for_status()
                return resp.json()
        except httpx.ConnectError as exc:
            raise HTTPException(
                status_code=503,
                detail=(
                    "O serviço de busca de músicas não está disponível. Tente novamente mais tarde."
                ),
            ) from exc
        except httpx.TimeoutException as exc:
            raise HTTPException(
                status_code=504,
                detail="O serviço de busca de músicas demorou para responder.",
            ) from exc
        except httpx.HTTPStatusError as exc:
            raise HTTPException(
                status_code=502,
                detail="O serviço de busca de músicas retornou um erro.",
            ) from exc
        except httpx.RequestError as exc:
            raise HTTPException(status_code=502, detail="Não foi possível consultar o serviço de busca de músicas.") from exc
        except ValueError as exc:
            raise HTTPException(status_code=502, detail="O serviço de busca de músicas retornou uma resposta inválida.") from exc
        
