from services.database.database import Database

from model.database import user, playlist, musicInPlaylist, music


def main():
    
    db = Database
    db.createAll(db.createEngine("sqlite:///Testeteste"))
    
    
    
    
    

if __name__ == "__main__":
    main()