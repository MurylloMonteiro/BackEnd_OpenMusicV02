from fastapi import FastAPI
import uvicorn

from controller.input.searchInputControllert import SearchInputRoutes 
from controller.input.playbackContentController import PlaybackContentRoutes

app = FastAPI()

app.include_router(SearchInputRoutes)
app.include_router(PlaybackContentRoutes)






if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
