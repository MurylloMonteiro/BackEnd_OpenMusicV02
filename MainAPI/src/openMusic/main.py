from openMusic.model.database import music, musicInPlaylist, playlist
from openMusic.database.database import Database

from openMusic.model.database import user

from openMusic.repository.userRepository import UserRepository 



def main():
    
    
  
    
    db = Database()
    db.initDb()
    
    dbSession = db.getSession()
    
    Ur = UserRepository()
    
    Ur.create(dbSession, name="Teste1", email="teste1@gmail.com", password="1234")
    Ur.create(dbSession, name="Teste2", email="teste2@gmail.com", password="1234")
    Ur.create(dbSession, name="Teste3", email="teste3@gmail.com", password="1234")
    Ur.create(dbSession, name="Teste4", email="teste4@gmail.com", password="1234")
    Ur.create(dbSession, name="Teste5", email="teste5@gmail.com", password="1234")
    Ur.create(dbSession, name="Teste6", email="teste6@gmail.com", password="1234")
            
    
    Users = Ur.get_by_name(session=dbSession, name="Teste1")
    
    print(Users.email)
    
    
    

if __name__ == "__main__":
    main()