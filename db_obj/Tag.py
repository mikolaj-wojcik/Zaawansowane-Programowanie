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
#userId,movieId,tag,timestamp
class Tag(Base):
    __tablename__ = "tag"
    id: Mapped[int] = mapped_column(primary_key=True)
    userId: Mapped[int] = Mapped[int]
    movieId: Mapped[int] = mapped_column(ForeignKey("movie.movieId"))
    tag: Mapped[str] = Mapped[str]
    timestamp: Mapped[int] = Mapped[int]
    movie: Mapped["Movie"] = relationship(back_populates="links")
    
   # def __repr__(self) -> str:
    #    return f"Tag(id={self.id!r}, movieId={self.movieId!r}, imdbId={self.imdbId!r}, tmdbId={self.tmdbId!r})"
