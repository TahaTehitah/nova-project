import pytest

pytestmark = pytest.mark.skip(reason="TODO: delete this line when you start your ticket")


def test_add_crew_member(client):
    response = client.post("/api/crew", json={"name": "Ada", "role": "pilot"})

    assert response.status_code == 201
    body = response.get_json()
    assert isinstance(body["id"], int)
    assert body["name"] == "Ada"
    assert body["role"] == "pilot"


def test_new_member_appears_in_the_list(client):
    added = client.post("/api/crew", json={"name": "Grace", "role": "engineer"}).get_json()

    response = client.get("/api/crew")

    assert response.status_code == 200
    assert added in response.get_json()


def test_each_member_gets_a_new_id(client):
    first = client.post("/api/crew", json={"name": "Yuri", "role": "commander"}).get_json()
    second = client.post("/api/crew", json={"name": "Sally", "role": "scientist"}).get_json()

    assert first["id"] != second["id"]


@pytest.mark.parametrize("body", [{"name": "Ada"}, {"role": "pilot"}, {}])
def test_missing_field_returns_400(client, body):
    response = client.post("/api/crew", json=body)

    assert response.status_code == 400


def test_body_that_is_not_json_returns_400(client):
    response = client.post("/api/crew", data="hello", content_type="text/plain")

    assert response.status_code == 400
