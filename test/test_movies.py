import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool
from db_obj import Base, Movie

from main import app, get_db


@pytest.fixture
def db_session():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session

    Base.metadata.drop_all(engine)


@pytest.fixture
def insert_movie(db_session):
    movies = [
        Movie(movieId=1, title="Test Movie", genres="Test Genres"),
        Movie(movieId=2, title="Test Movie 2", genres="Test Genres 2"),
        Movie(movieId=3, title="Test Movie 3", genres="Test Genres 3"),
    ]
    db_session.add_all(movies)
    db_session.commit()
    return db_session


@pytest.fixture
def client(insert_movie):
    def override_get_db():
        yield insert_movie

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def test_get_movies(client):
    response = client.get("/movies")
    assert response.status_code == 200
    assert len(response.json()) == 3
    assert response.json() == [
        {"movieId": 1, "title": "Test Movie", "genres": "Test Genres"},
        {"movieId": 2, "title": "Test Movie 2", "genres": "Test Genres 2"},
        {"movieId": 3, "title": "Test Movie 3", "genres": "Test Genres 3"},
    ]


def test_get_movie_by_id(client):
    response = client.get("/movies/3")
    assert response.status_code == 200
    assert response.json() == {"movieId": 3, "title": "Test Movie 3", "genres": "Test Genres 3"}


def test_not_found_movie(client):
    response = client.get("/movies/4")
    assert response.status_code == 404


def test_add_movie(client, insert_movie):
    response = client.post("/movies", json={"title": "Test Movie 4", "genres": "Test Genres 4"})
    assert response.status_code in (200, 201)
    assert response.json() == {"movieId": 4, "title": "Test Movie 4", "genres": "Test Genres 4"}

    assert insert_movie.get(Movie, 4) is not None


def test_update_movie(client):
    response = client.put("/movies/1", json={"title": "Updated Test Movie", "genres": "Updated Test Genres"})
    assert response.status_code == 200
    assert response.json() == {"movieId": 1, "title": "Updated Test Movie", "genres": "Updated Test Genres"}

    response = client.get("/movies/1")
    assert response.status_code == 200
    assert response.json() == {"movieId": 1, "title": "Updated Test Movie", "genres": "Updated Test Genres"}


def test_delete_movie(client):
    response = client.delete("/movies/1")
    assert response.status_code == 200
    assert response.json() == {"message": "Movie deleted successfully"}

    response = client.get("/movies/1")
    assert response.status_code == 404