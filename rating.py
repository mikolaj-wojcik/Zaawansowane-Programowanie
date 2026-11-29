import csv


class Rating():
    
    def __init__(self, userId: int,movieId: int,rating:float,timestamp: int):
        self.userId:int = userId
        self.movieId:int = movieId
        self.rating:float = rating
        self.timestamp:int = timestamp

def load_ratings_from_file(path):
    ratings_list = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  
        ratings_list = [Rating(int(userId),int(movieId),float(rating),int(timestamp)) for userId,movieId,rating,timestamp in reader]
    return ratings_list
    pass