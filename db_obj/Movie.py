from typing import List
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base


class Movie(Base):
    __tablename__ = "movie"

    movieId: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    genres: Mapped[str] = mapped_column(String(255))
    tags: Mapped[List["Tag"]] = relationship(
        back_populates="movie", cascade="all, delete-orphan"
    )
    links: Mapped[List["Link"]] = relationship(
        back_populates="movie", cascade="all, delete-orphan"
    )
    ratings: Mapped[List["Rating"]] = relationship(
        back_populates="movie", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"Movie(movieId={self.movieId!r}, title={self.title!r}, genres={self.genres!r})"