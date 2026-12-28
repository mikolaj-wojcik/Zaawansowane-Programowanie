from sqlalchemy import select
from sqlalchemy.orm import Session
from db_obj import Link, Rating, Movie,Tag
from db_obj.APIModels import models


def update_movie_in_db(engine, id_, movie_data: models.MovieCreate):
    with Session(engine) as session:
        movie = session.get(Movie, id_)
        if movie is None:
            return None

        if movie_data.genres is not None:
            movie.genres = movie_data.genres
        if movie_data.title is not None:
            movie.title = movie_data.title
        session.commit()
        session.refresh(movie)

        return movie
    pass
def update_rating_in_db(engine, id_, rating_data: models.RatingCreate):
    with Session(engine) as session:
        rating = session.get(Rating, id_)
        if rating is None:
            return None
        rating.rating = rating_data.rating
        rating.timestamp = rating_data.timestamp
        rating.userId = rating_data.userId
        if rating_data.movieId is not None:
            movie = session.get(Movie, rating_data.movieId)
            if movie is None:
                session.rollback()
                return -1
        rating.movieId = rating_data.movieId
        session.commit()
        session.refresh(rating)
        return rating


def update_link_in_db(engine, id_, link_data: models.LinkCreate):
    with Session(engine) as session:
        link = session.get(Link, id_)
        if link is None:
            return None
        link.imdbId = link_data.imdbId
        link.tmdbId = link_data.tmdbId
        if link_data.movieId is not None:
            movie = session.get(Movie, link_data.movieId)
            if movie is None:
                session.rollback()
                return -1
            link.movieId = link_data.movieId
        session.commit()
        session.refresh(link)
        return link

def update_tag_in_db(engine, id_, tag_data: models.TagCreate):
    with Session(engine) as session:
        tag = session.get(Tag, id_)
        if tag is None:
            return None
        tag.tag = tag_data.tag
        tag.timestamp = tag_data.timestamp
        tag.userId = tag_data.userId
        if tag_data.movieId is not None:
            movie = session.get(Movie, tag_data.movieId)
            if movie is None:
                session.rollback()
                return -1
            tag.movieId = tag_data.movieId
        session.commit()
        session.refresh(tag)
        return tag