import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
import uvicorn

from controller.input.searchInputControllert import SearchInputRoutes 
from controller.input.playbackContentController import PlaybackContentRoutes

app = FastAPI()

logger = logging.getLogger(__name__)


@app.exception_handler(HTTPException)
async def http_error_handler(request: Request, exc: HTTPException):
    codes = {400: "BAD_REQUEST", 404: "NOT_FOUND", 422: "VALIDATION_ERROR", 502: "UPSTREAM_ERROR", 503: "SERVICE_UNAVAILABLE", 504: "UPSTREAM_TIMEOUT"}
    message = exc.detail if isinstance(exc.detail, str) else "Não foi possível processar a solicitação."
    return JSONResponse(status_code=exc.status_code, content={"error": {"code": codes.get(exc.status_code, "REQUEST_ERROR"), "message": message}}, headers=exc.headers)


@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError):
    fields = [{"field": ".".join(str(part) for part in error["loc"][1:]), "message": "Valor inválido."} for error in exc.errors()]
    return JSONResponse(status_code=422, content={"error": {"code": "VALIDATION_ERROR", "message": "Os dados enviados são inválidos.", "fields": fields}})


@app.exception_handler(Exception)
async def unexpected_error_handler(request: Request, exc: Exception):
    logger.exception("Falha inesperada ao processar %s %s", request.method, request.url.path)
    return JSONResponse(status_code=500, content={"error": {"code": "INTERNAL_ERROR", "message": "Ocorreu um erro interno. Tente novamente mais tarde."}})

app.include_router(SearchInputRoutes)
app.include_router(PlaybackContentRoutes)




if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=9000, reload=True)
