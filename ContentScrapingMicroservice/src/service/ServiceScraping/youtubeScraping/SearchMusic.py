from youtube_search import YoutubeSearch




def youtubeSearch(search, requestMusicQuantity):
    result = YoutubeSearch(search, max_results=int(requestMusicQuantity)).to_dict()

    return result


print(youtubeSearch("Manoel gomees", 1))