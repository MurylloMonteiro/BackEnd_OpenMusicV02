from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

from openMusic.services.database.database import Base

class User(Base):
    __tablename__ = "user" 
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(150))
    password: Mapped[str] = mapped_column(String(255))
    isEnable: Mapped[bool] = mapped_column(default=True)
    
    
    