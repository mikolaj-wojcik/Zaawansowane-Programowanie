
from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from db_obj import Base, Movie
from db_obj.APIModels import models
from dotenv import load_dotenv
from load_data_from_db import load_movies_from_db, load_tags_from_db, load_ratings_from_db, load_links_from_db, add_movie_to_db, add_rating_to_db, add_link_to_db, add_tag_to_db
load_dotenv()
engine = create_engine("sqlite:///movies.db")
Base.metadata.create_all(engine)

'''
with Session(engine) as session:
    #session.add_all(load_movies_from_file(os.getenv("MOVIES_PATH")))
    #session.add_all(load_tags_from_file(os.getenv("TAGS_PATH")))
    #session.add_all(load_ratings_from_file(os.getenv("RATINGS_PATH")))
    session.add_all(load_link_from_file(os.getenv("LINKS_PATH")))
    session.commit()
    '''

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}



@app.get("/movies")
def get_movies():
    movies_list = load_movies_from_db(engine)

    return [a.__dict__ for a in movies_list]

@app.get("/ratings")
def get_ratings():
    ratings_list = load_ratings_from_db(engine)

    return [a.__dict__ for a in ratings_list]

@app.get("/links")
def get_links():
    links_list = load_links_from_db(engine)

    return [a.__dict__ for a in links_list]

@app.get("/tags")
def get_links():
    tags_list = load_tags_from_db(engine)

    return [a.__dict__ for a in tags_list]


@app.get("/movies/{movie_id}")
def get_movie(movie_id: int):
    movie = load_movies_from_db(engine, movie_id)
    return movie[0].__dict__

@app.get("/ratings/{rating_id}")
def get_rating(rating_id):
    rating = load_ratings_from_db(engine, rating_id)
    return rating[0].__dict__

@app.get("/links/{link_id}")
def get_link(link_id):
    link = load_links_from_db(engine, link_id)
    return link[0].__dict__

@app.get("/tags/{tag_id}")
def get_tag(tag_id):
    tag = load_tags_from_db(engine, tag_id)
    return tag[0].__dict__

@app.post("/movies")
def add_movie(movie: models.MovieCreate):
    mov = add_movie_to_db(engine, movie=movie)
    return mov

@app.post("/ratings")
def add_rating(rating: models.RatingCreate):
    rat = add_rating_to_db(engine, rating=rating)
    return rat
    pass

@app.post("/links")
def add_link(link: models.LinkCreate):
    lin = add_link_to_db(engine, link=link)
    return lin
    pass

@app.post("/tags")
def add_tag(tag: models.TagCreate):
    tag = add_tag_to_db(engine, tag=tag)
    return tag
    pass

