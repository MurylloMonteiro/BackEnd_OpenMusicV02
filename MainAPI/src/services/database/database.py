from sqlalchemy.orm import DeclarativeBase

from sqlalchemy import create_engine


class Base(DeclarativeBase):
    pass


class Database():
    
    def createEngine(datadase):
        return create_engine(datadase)
        
    def createAll(base):
        Base.metadata.create_all(base)