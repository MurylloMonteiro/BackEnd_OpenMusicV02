from sqlalchemy.orm import DeclarativeBase, sessionmaker

from sqlalchemy import create_engine


class Base(DeclarativeBase):
    pass


engine = create_engine("sqlite:///./DB/database")
sessionLocal = sessionmaker(bind=engine)

class Database():
    
    def initDb():
        return Base.metadata.create_all(engine)
    
    def getSession():
        return sessionLocal()
    
    
        
    