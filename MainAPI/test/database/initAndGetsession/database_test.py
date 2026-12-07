from openMusic.services.database.database import Database

from sqlalchemy.orm import Session

Db = Database()

def test_initDatabase():
    resp = Db.initDb()
    assert resp == None
    
    
def test_getSession():
    session = Db.getSession()
    assert isinstance(session, Session)
    
    
