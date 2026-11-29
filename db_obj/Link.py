from typing import Optional
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base


class Link(Base):
    __tablename__ = "link"

    id: Mapped[int] = mapped_column(primary_key=True)
    movieId: Mapped[int] = mapped_column(
        ForeignKey("movie.movieId"), unique=True
    )
    imdbId: Mapped[Optional[str]] = mapped_column(String(20))
    tmdbId: Mapped[Optional[int]]

    movie: Mapped["Movie"] = relationship(back_populates="links")

    def __repr__(self) -> str:
        return (
            f"Link(id={self.id!r}, movieId={self.movieId!r}, "
            f"imdbId={self.imdbId!r}, tmdbId={self.tmdbId!r})"
        )