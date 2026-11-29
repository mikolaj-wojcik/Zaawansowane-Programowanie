import csv


class Link():
    
    def __init__(self, movieId,imdbId,tmdbId):
        if movieId.isdigit():
            self.movieId:int = int(movieId)
        if imdbId.isdigit():
            self.imdbId:int = int(imdbId)
        if tmdbId.isdigit():
            self.tmdbId:int = int(tmdbId)

def load_links_from_file(path):
    ratings_list = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  
        
        ratings_list = [Link(movieId,imdbId,tmdbId) for movieId,imdbId,tmdbId in reader]
    return ratings_list
    pass