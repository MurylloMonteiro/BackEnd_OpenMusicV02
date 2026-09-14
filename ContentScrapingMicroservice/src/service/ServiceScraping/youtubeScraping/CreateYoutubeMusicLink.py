import yt_dlp

from ..ICreateMusicLink import ICreateMusicLink 

class CreateMusicLink(ICreateMusicLink):

    def createMusicLink(IdMusic):
        
        ydl_opts = {
                'quiet': True
            }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info((f"https://www.youtube.com/watch?v={IdMusic}"), download=False)
            
            return info["requested_formats"][0]["url"]


        

    
