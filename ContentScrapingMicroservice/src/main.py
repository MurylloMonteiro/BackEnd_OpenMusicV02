from fastapi import FastAPI
import uvicorn

from controller.input.searchInputControllert import SearchInputRoutes 
from controller.input.playbackContentController import PlaybackContentRoutes

from service.ServiceScraping.youtubeScraping.CreateMusicLink import CreateMusicLink

app = FastAPI()


create = CreateMusicLink()

app.include_router(SearchInputRoutes)
app.include_router(PlaybackContentRoutes)



if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
