from pydantic import BaseModel, ConfigDict


class MovieCreate(BaseModel):
    title: str
    genres: str

class MovieResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    movieId : int
    title : str
    genres : str

class TagCreate(BaseModel):
    tag: str
    timestamp: int
    userId: int
    movieId: int

class RatingCreate(BaseModel):
    rating: float
    timestamp: int
    userId: int
    movieId: int

class LinkCreate(BaseModel):
    movieId: int
    imdbId: int
    tmdbId: int

class LinkResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    movieId: int
    imdbId: int
    tmdbId: int
    id: int

class RatingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    movieId: int
    userId: int
    rating: float
    timestamp: int
    id: int

class TagResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    movieId: int
    userId: int
    tag: str
    timestamp: int
    id: int