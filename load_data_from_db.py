from sqlalchemy import select
from sqlalchemy.orm import Session
from db_obj import Link, Rating, Movie,Tag
from db_obj.APIModels import models


def load_tags_from_db(engine, id_ = None):
    tags =[]
    with Session(engine) as session:
        if id_ is not None:
            statement = select(Tag.movieId, Tag.tag, Tag.timestamp).where(Tag.id == int(id_))
        else:
            statement = select(Tag.movieId, Tag.tag, Tag.timestamp)

        tags = [Tag(movieId= idm, tag= tag, timestamp= timestamp) for idm, tag, timestamp in session.execute(statement).all()]
        return tags

def load_movies_from_db(engine, id_ = None):
    movies =[]
    with Session(engine) as session:
        if id_ is not None:
            statement = select(Movie.movieId, Movie.title, Movie.genres).where(Movie.movieId == int(id_))
        else:
            statement = select(Movie.movieId, Movie.title, Movie.genres)

        movies = [Movie(movieId= movieID, title = title, genres= genres ) for movieID, title, genres in session.execute(statement).all()]
        return movies


def load_links_from_db(engine, id_ = None):
    links =[]
    with Session(engine) as session:
        if id_ is not None:
            statement = select(Link.movieId, Link.imdbId, Link.tmdbId).where(Link.id == int(id_))
        else:
            statement = select(Link.movieId, Link.imdbId, Link.tmdbId)

        links = [Link(movieId= movieID, imdbId = imdbId, tmdbId= tmdbId ) for movieID, imdbId, tmdbId in session.execute(statement).all()]
        return links

def load_ratings_from_db(engine, id_ = None):
    ratings =[]
    with Session(engine) as session:
        if id_ is not None:
            statement = select(Rating.movieId, Rating.userId, Rating.rating, Rating.timestamp, Rating.id).where(Rating.id == int(id_))
        else:
            statement = select(Rating.movieId, Rating.userId, Rating.rating, Rating.timestamp)

        ratings = [Rating(movieId= movieID, userId = userId, rating= rating, timestamp = timestamp, id= _id ) for  movieID, userId, rating, timestamp, _id in session.execute(statement).all()]
        return ratings

def add_movie_to_db(engine, movie : models.MovieCreate):
    with Session(engine) as session:
        mov = Movie(title=movie.title, genres=movie.genres)
        session.add(mov)
        session.commit()
        session.refresh(mov)
        return mov

def add_rating_to_db(engine, rating : models.RatingCreate):
    with Session(engine) as session:
        rat = Rating(userId=rating.userId, movieId=rating.movieId, rating=rating.rating, timestamp=rating.timestamp)
        session.add(rat)
        session.commit()
        session.refresh(rat)
        return rat

def add_link_to_db(engine, link : models.LinkCreate):
    with Session(engine) as session:
        lin = Link(movieId=link.movieId, imdbId=link.imdbId, tmdbId=link.tmdbId)
        session.add(lin)
        session.commit()
        session.refresh(lin)
        return lin

def add_tag_to_db(engine, tag : models.TagCreate):
    with Session(engine) as session:
        tag = Tag(userId=tag.userId, movieId=tag.movieId, tag=tag.tag, timestamp=tag.timestamp)
        session.add(tag)
        session.commit()
        session.refresh(tag)
        return tag