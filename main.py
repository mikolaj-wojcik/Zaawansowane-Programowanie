
from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from db_obj import Base
from dotenv import load_dotenv
from load_data_from_db import load_movies_from_db, load_tags_from_db, load_ratings_from_db, load_links_from_db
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


@app.get("/movies/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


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
