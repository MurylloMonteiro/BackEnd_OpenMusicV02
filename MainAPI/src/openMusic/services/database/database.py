import os

from dotenv import load_dotenv
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from sqlalchemy import create_engine

load_dotenv()

class Base(DeclarativeBase):
    pass


engine = create_engine(os.environ.get("DATABASE"))
sessionLocal = sessionmaker(bind=engine)

class Database():
    
    def initDb(self):
        return Base.metadata.create_all(engine)
    
    def getSession(self):
        return sessionLocal()
    
    
        
    