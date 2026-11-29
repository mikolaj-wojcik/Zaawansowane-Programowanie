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

class Link(Base):
    __tablename__ = "link"
    id: Mapped[int] = mapped_column(primary_key=True)
    movieId: Mapped[int] = mapped_column(ForeignKey("movie.movieId"))
    imdbId: Mapped[int] = Mapped[Optional[int]]
    tmdbId: Mapped[int] = Mapped[Optional[int]]

    movie: Mapped["Movie"] = relationship(back_populates="links")
    
    def __repr__(self) -> str:
        return f"Link(id={self.id!r}, movieId={self.movieId!r}, imdbId={self.imdbId!r}, tmdbId={self.tmdbId!r})"
