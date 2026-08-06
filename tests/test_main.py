import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from fastapi.testclient import TestClient
from main import app, WEATHER_CONDITIONS

client = TestClient(app)


def test_get_weather_status_code():
    response = client.get("/weather/東京")
    assert response.status_code == 200


def test_get_weather_response_fields():
    response = client.get("/weather/大阪")
    data = response.json()
    assert "region" in data
    assert "weather" in data
    assert "min_temp" in data
    assert "max_temp" in data


def test_get_weather_region():
    response = client.get("/weather/名古屋")
    data = response.json()
    assert data["region"] == "名古屋"


def test_get_weather_condition_valid():
    response = client.get("/weather/東京")
    data = response.json()
    assert data["weather"] in WEATHER_CONDITIONS


def test_get_weather_temp_range():
    response = client.get("/weather/東京")
    data = response.json()
    assert data["min_temp"] < data["max_temp"]


def test_get_weather_temp_values():
    for _ in range(20):
        response = client.get("/weather/東京")
        data = response.json()
        assert -10 <= data["min_temp"] <= 25
        assert data["min_temp"] < data["max_temp"]
        assert data["max_temp"] <= 45
