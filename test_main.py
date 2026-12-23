import pytest
from fastapi.testclient import TestClient

import database
from main import app

GOOD_READING = {"co2_ppm": 850, "temperature_c": 21.5, "humidity_pct": 38}


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_NAME", tmp_path / "test.db")
    database.create_table()
    return TestClient(app)


def test_valid_reading_is_saved(client):
    response = client.post("/readings", json=GOOD_READING)
    assert response.status_code == 201
    assert response.json()["co2_ppm"] == 850


def test_invalid_humidity_is_rejected(client):
    bad_reading = {**GOOD_READING, "humidity_pct": 150}
    response = client.post("/readings", json=bad_reading)
    assert response.status_code == 422


def test_latest_is_404_when_empty(client):
    response = client.get("/readings/latest")
    assert response.status_code == 404

def test_latest_returns_newest(client):
    client.post("/readings", json=GOOD_READING)
    client.post("/readings", json={**GOOD_READING, "co2_ppm": 1200})

    response = client.get("readings/latest")

    assert response.status_code == 200
    assert response.json()["co2_ppm"] == 1200