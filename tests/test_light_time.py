import pytest

pytestmark = pytest.mark.skip(reason="TODO: delete this line when you start your ticket")


def test_earth_to_moon(client):
    response = client.get("/api/light-time?km=384400")

    assert response.status_code == 200
    assert response.get_json() == {"km": 384400, "seconds": 1.28, "minutes": 0.02}


def test_sun_to_earth(client):
    response = client.get("/api/light-time?km=149600000")

    assert response.status_code == 200
    assert response.get_json()["seconds"] == 499.01
    assert response.get_json()["minutes"] == 8.32


def test_zero_km(client):
    response = client.get("/api/light-time?km=0")

    assert response.status_code == 200
    assert response.get_json()["seconds"] == 0


@pytest.mark.parametrize("query", ["", "km=far", "km=-10"])
def test_missing_or_invalid_km_returns_400(client, query):
    response = client.get(f"/api/light-time?{query}")

    assert response.status_code == 400
