from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String

from openMusic.services.database.database import Base


class Music(Base):
    __tablename__ = "music"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(150))
    idMusic: Mapped[str] = mapped_column(String(150))
    genere: Mapped[str] = mapped_column(String(100))
    thumbnail: Mapped[str] = mapped_column(String(255), default="")
    posTime: Mapped[int]

