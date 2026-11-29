from typing import List
from typing import Optional
from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

class Base(DeclarativeBase):
    pass

class Movie(Base):
    __tablename__ = "movie"
    movieId: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = Mapped[Optional[int]]
    tags: Mapped[List[str]] = Mapped[List[Optional[str]]]
    links: Mapped[List["Link"]] = relationship(
         back_populates="movie", cascade="all, delete-orphan"
     )
    
    def __repr__(self) -> str:
        return f"Movie(id={self.id!r}, movieId={self.movieId!r}, imdbId={self.imdbId!r}, tmdbId={self.tmdbId!r})"
