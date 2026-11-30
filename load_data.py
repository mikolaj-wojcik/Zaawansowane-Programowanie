from db_obj.Movie import Movie
from db_obj.Tag import Tag
from db_obj.Rating import Rating
from db_obj.Link import Link
import csv

def load_movies_from_file(path):
    movie_list = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        movie_list = [Movie(movieId=id, title=name, genres=gen) for id, name, gen in reader]
    return movie_list
    pass


def load_tags_from_file(path):
    tag_list = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        tag_list = [Tag(userId=userId, movieId=movieId, tag = tag, timestamp=timestamp) for userId, movieId, tag, timestamp in reader]
    return tag_list

def load_ratings_from_file(path):
    rating_list = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        ratings_list = [Link(userId=userId, movieId=movieId, rating=rating, timestamp=timestamp) for
                        userId, movieId, rating, timestamp in reader]
    return ratings_list
    pass

def load_link_from_file(path):
    link_list = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        link_list = [Link( movieId=movieId, imdbId=imdbId, tmdbId=tmdbId) for
                        movieId, imdbId, tmdbId in reader]
    return link_list
    pass