from fastapi import FastAPI
from fastapi.testclient import TestClient
import pytest
from sqlmodel import Session, SQLModel, create_engine

import src.models
from src.models.bikepart import BikePart
from src.utils.database import get_session
from src.utils.web import router


@pytest.fixture
def database(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'test.db'}")
    SQLModel.metadata.create_all(engine)
    yield engine
    engine.dispose()


@pytest.fixture
def client(database):
    app = FastAPI()
    app.include_router(router)

    def get_test_session():
        with Session(database) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    with TestClient(app) as test_client:
        yield test_client


def test_home_page_renders_template(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Bike Configurator API" in response.text
    assert "/api/accessoryparts" in response.text
    assert 'name="part_name"' in response.text


def test_search_returns_bike_parts_matching_name_case_insensitively(
    client, database
):
    with Session(database) as session:
        session.add_all(
            [
                BikePart(name="Brake levers"),
                BikePart(name="Crankset"),
            ]
        )
        session.commit()

    response = client.post("/search", data={"part_name": "BRAKE"})

    assert response.status_code == 200
    assert "Brake levers" in response.text
    assert "Crankset" not in response.text


def test_search_rejects_blank_part_name(client):
    response = client.post("/search", data={"part_name": "   "})

    assert response.status_code == 422


def test_search_displays_message_when_no_parts_match(client):
    response = client.post("/search", data={"part_name": "unmatched"})

    assert response.status_code == 200
    assert "No bike parts found." in response.text
