from sqlalchemy import select
from sqlalchemy.orm import Session
from openMusic.interfaces.database import Idatabase
from openMusic.model.database.user import User
from openMusic.model.model.user import UserCacheCode

temporaryCacheDatabase = []


class UserRepository(Idatabase):

    def create(self, session: Session, name: str, email: str, password: str) -> User:
        new_user = User(name=name, email=email, password=password)
        session.add(new_user)
        session.commit()
        session.refresh(new_user)
        return new_user

    def get_by_id(self, session: Session, userID: int) -> User | None:
        return session.get(User, userID)

    def get_all_user(self, session: Session) -> list[User]:
        dataR = select(User)
        return list(session.scalars(dataR))

    def get_by_name(self, session: Session, name: str) -> User | None:
        dataR = select(User).where(User.name == name)
        return session.scalars(dataR).first()

    def get_by_email(self, session: Session, email: str) -> User | None:
        dataR = select(User).where(User.email == email)
        return session.scalars(dataR).first()

    def update(self, session: Session, user_id: int, values: dict) -> User | None:
        user = self.get_by_id(session, user_id)
        if user is None:
            return None
        for key, value in values.items():
            setattr(user, key, value)
        session.commit()
        session.refresh(user)
        return user

    def update_password(
        self, session: Session, email: str, password: str
    ) -> User | None:
        user = self.get_by_email(session, email)
        if user is None:
            return None
        user.password = password
        session.commit()
        session.refresh(user)
        return user

    def delete(self, session: Session, user_id: int) -> bool:
        user = self.get_by_id(session, user_id)
        if user is None:
            return False
        session.delete(user)
        session.commit()
        return True

    def create_code_user_cache(self, userCacheCode: UserCacheCode):
        temporaryCacheDatabase.append(userCacheCode)

    def get_by_email_cache(self, mail: str):
        return next(
            (cached_code for cached_code in temporaryCacheDatabase if cached_code.mail == mail),
            None,
        )

    def delete_code_user_cache(self, mail: str) -> bool:
        for index, cached_code in enumerate(temporaryCacheDatabase):
            if cached_code.mail == mail:
                temporaryCacheDatabase.pop(index)
                return True
        return False
