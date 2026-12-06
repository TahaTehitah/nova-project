import pytest

pytestmark = pytest.mark.skip(reason="TODO: delete this line when you start your ticket")


def test_au_to_km(client):
    response = client.get("/api/convert?value=1&from=au&to=km")

    assert response.status_code == 200
    assert response.get_json() == {"value": 1, "from": "au", "to": "km", "result": 149597870.7}


def test_km_to_au(client):
    response = client.get("/api/convert?value=149597870.7&from=km&to=au")

    assert response.get_json()["result"] == 1


def test_light_year_to_au(client):
    response = client.get("/api/convert?value=1&from=ly&to=au")

    assert response.get_json()["result"] == 63241.08


def test_same_unit(client):
    response = client.get("/api/convert?value=42&from=km&to=km")

    assert response.get_json()["result"] == 42


@pytest.mark.parametrize(
    "query",
    ["from=au&to=km", "value=big&from=au&to=km", "value=1&to=km", "value=1&from=au", "value=1&from=miles&to=km"],
)
def test_missing_or_invalid_input_returns_400(client, query):
    response = client.get(f"/api/convert?{query}")

    assert response.status_code == 400
