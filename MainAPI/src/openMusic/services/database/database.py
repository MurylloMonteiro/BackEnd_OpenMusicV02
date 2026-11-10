import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()

class Base(DeclarativeBase):
    pass

class Database:

    def __init__(self):
        self.engine = create_engine(os.environ["DATABASE"])
        self.session_local = sessionmaker(bind=self.engine)

    def get_session(self):
        return self.session_local()

    # Compatibility with existing service and test callers.
    def getSession(self):
        return self.get_session()

    def initDb(self):
        return None

    def create_tables(self):
        Base.metadata.create_all(self.engine)
