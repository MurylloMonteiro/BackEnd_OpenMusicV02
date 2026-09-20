from sqlalchemy import select


from sqlalchemy.orm import Session

from model.database.user import User

def create_user(session: Session, name: str, email: str, password: str) -> User: 
    newUser = User(
        name = name,
        email = email,
        password = password
    ) 
    
    session.add(newUser)
    session.commit()
    session.refresh(newUser)

    return newUser

def get_all_user(session: Session):
    dataR = select(User)
    return list(session.scalars(dataR))