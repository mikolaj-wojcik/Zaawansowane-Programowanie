import csv
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from db_obj import Base, Movie, Link, Rating, Tag
from dotenv import load_dotenv
from load_data import load_movies_from_file
load_dotenv()
engine = create_engine("sqlite:///movies.db")
#Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)


with Session(engine) as session:
    session.add_all(load_movies_from_file(os.getenv("MOVIES_PATH")))
    session.commit()