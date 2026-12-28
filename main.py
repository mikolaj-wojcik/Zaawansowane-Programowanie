
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from db_obj import Base, Movie
from db_obj.APIModels import models
from dotenv import load_dotenv

from db_obj.APIModels.models import MovieCreate
from load_data_from_db import load_movies_from_db, load_tags_from_db, load_ratings_from_db, load_links_from_db, add_movie_to_db, add_rating_to_db, add_link_to_db, add_tag_to_db
from update_data_in_db import update_movie_in_db, update_rating_in_db, update_link_in_db, update_tag_in_db
from delete_data_from_db import delete_movie_from_db, delete_rating_from_db, delete_link_from_db, delete_tag_from_db
load_dotenv()
engine = create_engine("sqlite:///movies.db")
Base.metadata.create_all(engine)

def get_db():
    with Session(engine) as session:
        yield session

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}



@app.get("/movies")
def get_movies( db: Session = Depends(get_db)):
    movies_list = load_movies_from_db(db)

    return [a.__dict__ for a in movies_list]

@app.get("/ratings")
def get_ratings( db: Session = Depends(get_db)):
    ratings_list = load_ratings_from_db(db)

    return [a.__dict__ for a in ratings_list]

@app.get("/links")
def get_links( db: Session = Depends(get_db)):
    links_list = load_links_from_db(db)

    return [a.__dict__ for a in links_list]

@app.get("/tags")
def get_links( db: Session = Depends(get_db)):
    tags_list = load_tags_from_db(db)

    return [a.__dict__ for a in tags_list]


@app.get("/movies/{movie_id}")
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = load_movies_from_db(db, movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie[0].__dict__

@app.get("/ratings/{rating_id}")
def get_rating(rating_id, db: Session = Depends(get_db)):
    rating = load_ratings_from_db(db, rating_id)
    if not rating:
        raise HTTPException(status_code=404, detail="Rating not found")
    return rating[0].__dict__

@app.get("/links/{link_id}")
def get_link(link_id, db: Session = Depends(get_db)):
    link = load_links_from_db(db, link_id)
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")
    return link[0].__dict__

@app.get("/tags/{tag_id}")
def get_tag(tag_id, db: Session = Depends(get_db)):
    tag = load_tags_from_db(db, tag_id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    return tag[0].__dict__

@app.post("/movies")
def add_movie(movie: models.MovieCreate, db: Session = Depends(get_db)):
    mov = add_movie_to_db(db, movie=movie)
    return mov

@app.post("/ratings")
def add_rating(rating: models.RatingCreate,  db: Session = Depends(get_db)):
    rat = add_rating_to_db(db, rating=rating)
    return rat
    pass

@app.post("/links")
def add_link(link: models.LinkCreate,  db: Session = Depends(get_db)):
    lin = add_link_to_db(db, link=link)
    return lin
    pass

@app.post("/tags")
def add_tag(tag: models.TagCreate, db: Session = Depends(get_db)):
    tag = add_tag_to_db(db, tag=tag)
    return tag


@app.put("/movies/{movie_id}", response_model=models.MovieResponse)
def update_movie(movie_id: int, movie_data: MovieCreate,  db: Session = Depends(get_db)):
    movie = update_movie_in_db(db, movie_id, movie_data)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie

@app.put("/ratings/{rating_id}", response_model=models.RatingResponse)
def update_ratings(rating_id, rating_data: models.RatingCreate, db: Session = Depends(get_db)):
    rating = update_rating_in_db(db, rating_id, rating_data)
    if rating is None:
        raise HTTPException(status_code=404, detail="Rating not found")
    if rating == -1:
        raise HTTPException(status_code=400, detail="Movie not found")
    return rating

@app.put("/links/{link_id}", response_model=models.LinkResponse)
def update_link(link_id, link_data: models.LinkCreate, db: Session = Depends(get_db)):
    link = update_link_in_db(db, link_id, link_data)
    if link is None:
        raise HTTPException(status_code=404, detail="Link not found")
    if link == -1:
        raise HTTPException(status_code=400, detail="Movie not found")
    return link

@app.put("/tags/{tag_id}", response_model=models.TagResponse)
def update_tag(tag_id, tag_data: models.TagCreate, db: Session = Depends(get_db)):
    tag = update_tag_in_db(db, tag_id, tag_data)
    if tag is None:
        raise HTTPException(status_code=404, detail="Tag not found")
    if tag == -1:
        raise HTTPException(status_code=400, detail="Movie not found")
    return tag

@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    resp = delete_movie_from_db(db, movie_id)
    if resp is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return {"message": "Movie deleted successfully"}

@app.delete("/ratings/{rating_id}")
def delete_rating(rating_id: int, db: Session = Depends(get_db)):
    resp = delete_rating_from_db(db, rating_id)
    if resp is None:
        raise HTTPException(status_code=404, detail="Rating not found")
    return {"message": "Rating deleted successfully"}

@app.delete("/links/{link_id}")
def delete_link(link_id: int, db: Session = Depends(get_db)):
    resp = delete_link_from_db(db, link_id)
    if resp is None:
        raise HTTPException(status_code=404, detail="Link not found")
    return {"message": "Link deleted successfully"}

@app.delete("/tags/{tag_id}")
def delete_tag(tag_id: int, db: Session = Depends(get_db)):
    resp = delete_tag_from_db(db, tag_id)
    if resp is None:
        raise HTTPException(status_code=404, detail="Tag not found")
    return {"message": "Tag deleted successfully"}
