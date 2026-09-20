from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, column

from ..services.database.database import Base

class music(Base):
    __tablename__ = "music"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), unique=True)
    password: Mapped[str] = mapped_column(String(255))
    isEnable: Mapped[bool] = mapped_column(default=True)
    
    
    
