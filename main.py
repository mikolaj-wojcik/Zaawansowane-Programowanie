from fastapi import FastAPI
from movie import Movie, load_movies_from_file
from rating import Rating, load_ratings_from_file
from links import Link, load_links_from_file
from tags import Tag, load_tags_from_file
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/movies/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


@app.get("/movies")
def get_movies():
    movies_list = load_movies_from_file(os.getenv('MOVIES_PATH'))

    return [a.__dict__ for a in movies_list]

@app.get("/ratings")
def get_ratings():
    ratings_list = load_ratings_from_file(os.getenv('RATINGS_PATH'))

    return [a.__dict__ for a in ratings_list]

@app.get("/links")
def get_links():
    links_list = load_links_from_file(os.getenv('LINKS_PATH'))

    return [a.__dict__ for a in links_list]

@app.get("/tags")
def get_links():
    tags_list = load_tags_from_file(os.getenv('TAGS_PATH'))

    return [a.__dict__ for a in tags_list]