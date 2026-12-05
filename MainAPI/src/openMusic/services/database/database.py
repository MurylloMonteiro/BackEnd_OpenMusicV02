import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()


class Base(DeclarativeBase):
    pass


class Database:

    def __init__(self):
        self.databaseURL = URL.create(
            "mysql+pymysql",
            username=os.environ["DATABASEUSER"],
            password=os.environ["DATABASEPASSWORD"],
            host=os.environ["DATABASEHOST"],
            port=int(os.environ.get("DATABASEPORT", "3306")),
            database=os.environ["DATABASE"],
            query={"charset": "utf8mb4"},
        )

        self.engine = create_engine(self.databaseURL, pool_pre_ping=True)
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
