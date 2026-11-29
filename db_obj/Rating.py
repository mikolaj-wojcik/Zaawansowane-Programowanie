from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base


class Rating(Base):
    __tablename__ = "rating"

    id: Mapped[int] = mapped_column(primary_key=True)
    userId: Mapped[int]
    movieId: Mapped[int] = mapped_column(ForeignKey("movie.movieId"))
    rating: Mapped[float]
    timestamp: Mapped[int]

    movie: Mapped["Movie"] = relationship(back_populates="ratings")

    def __repr__(self) -> str:
        return (
            f"Rating(id={self.id!r}, userId={self.userId!r}, "
            f"movieId={self.movieId!r}, rating={self.rating!r})"
        )