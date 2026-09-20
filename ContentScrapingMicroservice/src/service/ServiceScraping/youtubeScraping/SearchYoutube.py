from youtube_search import YoutubeSearch

from ..ISearchMusic import ISearchMusic

class SearchYoutube(ISearchMusic):
    
    def searchMusic(search, requestMusicQuantity):
        result = YoutubeSearch(search, max_results=int(requestMusicQuantity)).to_dict()  
        return result
