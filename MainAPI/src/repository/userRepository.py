from sqlalchemy import select

from sqlalchemy.orm import Session

from intefaces.database import Idatabase

from model.database.user import User

class UserRepository(Idatabase):

    def create(Self, session: Session, name: str, email: str, password: str) -> User: 
        newUser = User(
            name = name,
            email = email,
            password = password
        ) 
        
        session.add(newUser)
        session.commit()
        session.refresh(newUser)

        return newUser

    def get_by_id(Self, session: Session, userID: int):
            return session.get(User, userID)

    def get_all_user(Self, session: Session):
        dataR = select(User)
        return list(session.scalars(dataR))

    def get_by_name(Self, session: Session, name: str):
        dataR = select(User).where(User.name == name)
        return session.scalars(dataR).first()
            
    def get_by_email(Self, session: Session, email: str):
        dataR = select(User).where(User.email == email)
        return session.scalars(dataR).first()
    
    def update(Self):
        pass
    
    def delete(Self):
        pass
