import re

import pytest

from app.features.mission_name import ADJECTIVES, NOUNS

pytestmark = pytest.mark.skip(reason="TODO: delete this line when you start your ticket")

NAME_FORMAT = re.compile(r"^([A-Z]+)-([A-Z]+)-(\d{2})$")


def test_name_has_the_right_format(client):
    response = client.get("/api/mission-name?seed=42")

    assert response.status_code == 200
    body = response.get_json()
    assert body["seed"] == 42
    adjective, noun, number = NAME_FORMAT.match(body["name"]).groups()
    assert adjective in ADJECTIVES
    assert noun in NOUNS
    assert 10 <= int(number) <= 99


def test_same_seed_gives_same_name(client):
    first = client.get("/api/mission-name?seed=7").get_json()["name"]
    second = client.get("/api/mission-name?seed=7").get_json()["name"]

    assert first == second


def test_different_seeds_give_different_names(client):
    names = {client.get(f"/api/mission-name?seed={seed}").get_json()["name"] for seed in range(10)}

    assert len(names) > 1


def test_no_seed_gives_a_random_name(client):
    response = client.get("/api/mission-name")

    assert response.status_code == 200
    assert response.get_json()["seed"] is None
    assert NAME_FORMAT.match(response.get_json()["name"])


@pytest.mark.parametrize("seed", ["abc", "4.2"])
def test_invalid_seed_returns_400(client, seed):
    response = client.get(f"/api/mission-name?seed={seed}")

    assert response.status_code == 400
