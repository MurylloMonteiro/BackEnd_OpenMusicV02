from sqlalchemy import select
from sqlalchemy.orm import Session
from openMusic.intefaces.database import Idatabase
from openMusic.model.database.user import User


class UserRepository(Idatabase):

    def create(Self, session: Session, name: str, email: str, password: str) -> User: 
        try: 
            newUser = User(
                        name = name,
                        email = email,
                        password = password
                    ) 
                    
            session.add(newUser)
            session.commit()
            session.refresh(newUser)
            session.close()
            
            return newUser
        except Exception as err:
            print(err)
            raise err
                

    def get_by_id(Self, session: Session, userID: int) -> User | None:
            return session.get(User, userID)

    def get_all_user(Self, session: Session) ->  User | None:
        dataR = select(User)
        return list(session.scalars(dataR))

    def get_by_name(Self, session: Session, name: str) -> User | None:
        dataR = select(User).where(User.name == name)
        return session.scalars(dataR).first()
            
    def get_by_email(Self, session: Session, email: str) -> User | None:
        dataR = select(User).where(User.email == email)
        return session.scalars(dataR).first()
    
    def update(Self) -> User | None:
        pass
    
    
    
    def delete(Self) -> User | None:
        pass
