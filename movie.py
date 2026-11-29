import csv

class Movie():
    
    def __init__(self, id, title, genres):
        self.id:int = id
        self.title:str = title
        self.genres:str = genres

def load_movies_from_file(path):
    movie_list = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  
        movie_list = [Movie(id,name, gen) for id, name, gen in reader]
    return movie_list
    pass