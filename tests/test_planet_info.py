import pytest

pytestmark = pytest.mark.skip(reason="TODO: delete this line when you start your ticket")


def test_mars(client):
    response = client.get("/api/planets/mars")

    assert response.status_code == 200
    assert response.get_json() == {
        "name": "mars",
        "gravity_ms2": 3.7,
        "orbit_days": 687.0,
        "distance_from_sun_mkm": 228.0,
    }


def test_jupiter(client):
    response = client.get("/api/planets/jupiter")

    assert response.status_code == 200
    assert response.get_json()["gravity_ms2"] == 23.1


def test_name_is_not_case_sensitive(client):
    response = client.get("/api/planets/MaRs")

    assert response.status_code == 200
    assert response.get_json()["name"] == "mars"


def test_unknown_planet_returns_404(client):
    response = client.get("/api/planets/pluto")

    assert response.status_code == 404
