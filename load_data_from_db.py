from sqlalchemy import select
from sqlalchemy.orm import Session
from db_obj import Link, Rating, Movie,Tag


def load_tags_from_db(engine):
    tags =[]
    with Session(engine) as session:
        statement = select(Tag.movieId, Tag.tag, Tag.timestamp)

        tags = [Tag(movieId= idm, tag= tag, timestamp= timestamp) for idm, tag, timestamp in session.execute(statement).all()]
        return tags

def load_movies_from_db(engine):
    movies =[]
    with Session(engine) as session:

        statement = select(Movie.movieId, Movie.title, Movie.genres)

        movies = [Movie(movieId= movieID, title = title, genres= genres ) for movieID, title, genres in session.execute(statement).all()]
        return movies


def load_links_from_db(engine):
    links =[]
    with Session(engine) as session:
        statement = select(Link.movieId, Link.imdbId, Link.tmdbId)

        links = [Link(movieId= movieID, imdbId = imdbId, tmdbId= tmdbId ) for movieID, imdbId, tmdbId in session.execute(statement).all()]
        return links

def load_ratings_from_db(engine):
    ratings =[]
    with Session(engine) as session:
        statement = select(Rating.movieId, Rating.userId, Rating.rating, Rating.timestamp)

        ratings = [Rating(movieId= movieID, userId = userId, rating= rating, timestamp = timestamp ) for movieID, userId, rating, timestamp in session.execute(statement).all()]
        return ratings