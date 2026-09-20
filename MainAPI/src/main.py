from services.database.database import Database

from model.database import user, playlist, musicInPlaylist, music


from repository.user import userRepository

def main():
    
    db =  Database
    
    db.initDb()
    dbSession = db.getSession()
    
    
    userRepository.create_user(dbSession, name="Teste1", email="teste1@gmail.com", password="1234")
    userRepository.create_user(dbSession, name="Teste2", email="teste2@gmail.com", password="1234")
    userRepository.create_user(dbSession, name="Teste3", email="teste3@gmail.com", password="1234")
    userRepository.create_user(dbSession, name="Teste4", email="teste4@gmail.com", password="1234")
    userRepository.create_user(dbSession, name="Teste5", email="teste5@gmail.com", password="1234")
    userRepository.create_user(dbSession, name="Teste6", email="teste6@gmail.com", password="1234")
            
        
    
    Users = userRepository.get_all_user(dbSession)
    
    
    for i in range(len(Users)):
        print(Users[i].name)
    
    
    

if __name__ == "__main__":
    main()