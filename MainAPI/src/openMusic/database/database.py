from sqlalchemy.orm import DeclarativeBase, sessionmaker

from sqlalchemy import create_engine

from openMusic.exceptions.databaseExceptions.initDatabase import InitDatabaseNotFoundError

from dotenv import load_dotenv
import os

class Base(DeclarativeBase):
    pass

load_dotenv()

engine = create_engine(os.getenv("DATABASE"))
sessionLocal = sessionmaker(bind=engine)

class Database():
    
    def initDb(self):
        try:
            return Base.metadata.create_all(engine)                 
        except ValueError as erro:
            return erro
    
    def getSession(self):
        try: 
            return sessionLocal()
        except ValueError as erro : 
            return erro
            
        
            
    
    
        
    