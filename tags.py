import csv


class Tag():
    
    def __init__(self, userId,movieId,tag,timestamp):
        self.userId:int = userId
        self.movieId:int = movieId
        self.tag:str = tag
        self.timestamp:int = timestamp

def load_tags_from_file(path):
    ratings_list = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  
        ratings_list = [Tag(userId,movieId,tag,timestamp) for userId,movieId,tag,timestamp in reader]
    return ratings_list
    pass