import pytest

pytestmark = pytest.mark.skip(reason="TODO: delete this line when you start your ticket")


def test_weight_on_mars(client):
    response = client.get("/api/weight?kg=70&planet=mars")

    assert response.status_code == 200
    assert response.get_json() == {"planet": "mars", "earth_kg": 70, "planet_kg": 26.43}


def test_weight_on_jupiter(client):
    response = client.get("/api/weight?kg=50&planet=jupiter")

    assert response.status_code == 200
    assert response.get_json()["planet_kg"] == 117.86


def test_weight_on_earth_is_unchanged(client):
    response = client.get("/api/weight?kg=70&planet=earth")

    assert response.get_json()["planet_kg"] == 70


@pytest.mark.parametrize("query", ["planet=mars", "kg=abc&planet=mars", "kg=-5&planet=mars"])
def test_missing_or_invalid_kg_returns_400(client, query):
    response = client.get(f"/api/weight?{query}")

    assert response.status_code == 400


def test_missing_planet_returns_400(client):
    response = client.get("/api/weight?kg=70")

    assert response.status_code == 400


def test_unknown_planet_returns_404(client):
    response = client.get("/api/weight?kg=70&planet=pluto")

    assert response.status_code == 404
