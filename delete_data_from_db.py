from sqlalchemy import select
from sqlalchemy.orm import Session
from db_obj import Link, Rating, Movie,Tag
from db_obj.APIModels import models

def delete_movie_from_db(engine, id_):
    with Session(engine) as session:
        movie = session.get(Movie, id_)
        if movie is None:
            return None
        session.delete(movie)
        session.commit()
        return 0

def delete_rating_from_db(engine, id_):
    with Session(engine) as session:
        if session.get(Rating, id_) is None:
            return None
        session.delete(session.get(Rating, id_))
        session.commit()
        return 0

def delete_tag_from_db(engine, id_):
    with Session(engine) as session:
        if session.get(Tag, id_) is None:
            return None
        session.delete(session.get(Tag, id_))
        session.commit()
        return 0

def delete_link_from_db(engine, id_):
    with Session(engine) as session:
        if session.get(Link, id_) is None:
            return None
        session.delete(session.get(Link, id_))
        session.commit()
        return 0
