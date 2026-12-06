import pytest

pytestmark = pytest.mark.skip(reason="TODO: delete this line when you start your ticket")


def test_age_on_mars(client):
    response = client.get("/api/age?years=30&planet=mars")

    assert response.status_code == 200
    assert response.get_json() == {"planet": "mars", "earth_years": 30, "planet_years": 15.95}


def test_age_on_mercury(client):
    response = client.get("/api/age?years=10&planet=mercury")

    assert response.status_code == 200
    assert response.get_json()["planet_years"] == 41.5


def test_age_on_earth_is_unchanged(client):
    response = client.get("/api/age?years=30&planet=earth")

    assert response.get_json()["planet_years"] == 30


@pytest.mark.parametrize("query", ["planet=mars", "years=old&planet=mars", "years=-1&planet=mars"])
def test_missing_or_invalid_years_returns_400(client, query):
    response = client.get(f"/api/age?{query}")

    assert response.status_code == 400


def test_missing_planet_returns_400(client):
    response = client.get("/api/age?years=30")

    assert response.status_code == 400


def test_unknown_planet_returns_404(client):
    response = client.get("/api/age?years=30&planet=pluto")

    assert response.status_code == 404
