import pytest

pytestmark = pytest.mark.skip(reason="TODO: delete this line when you start your ticket")


def test_earth_and_mars(client):
    response = client.get("/api/compare?a=earth&b=mars")

    assert response.status_code == 200
    assert response.get_json() == {"a": "earth", "b": "mars", "distance_mkm": 78.4, "closer_to_sun": "earth"}


def test_order_does_not_change_the_answer(client):
    response = client.get("/api/compare?a=mars&b=earth")

    assert response.get_json()["distance_mkm"] == 78.4
    assert response.get_json()["closer_to_sun"] == "earth"


def test_jupiter_and_mercury(client):
    response = client.get("/api/compare?a=jupiter&b=mercury")

    assert response.get_json()["distance_mkm"] == 720.6
    assert response.get_json()["closer_to_sun"] == "mercury"


@pytest.mark.parametrize("query", ["a=earth", "b=mars", ""])
def test_missing_planet_returns_400(client, query):
    response = client.get(f"/api/compare?{query}")

    assert response.status_code == 400


def test_unknown_planet_returns_404(client):
    response = client.get("/api/compare?a=earth&b=pluto")

    assert response.status_code == 404
