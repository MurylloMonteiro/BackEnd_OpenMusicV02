from sqlalchemy.orm import DeclarativeBase, sessionmaker

from sqlalchemy import create_engine

from dotenv import load_dotenv
import os

class Base(DeclarativeBase):
    pass

load_dotenv()


engine = create_engine(os.getenv("DATABASE"))
sessionLocal = sessionmaker(bind=engine)

class Database():

    
    def initDb(self):
        return Base.metadata.create_all(engine)
    
    def getSession(self):
        return sessionLocal()
    
    
        
    