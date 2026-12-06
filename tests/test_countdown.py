from datetime import date, timedelta

import pytest

pytestmark = pytest.mark.skip(reason="TODO: delete this line when you start your ticket")


def test_future_launch(client):
    launch = date.today() + timedelta(days=10)

    response = client.get(f"/api/countdown?date={launch.isoformat()}")

    assert response.status_code == 200
    assert response.get_json() == {"date": launch.isoformat(), "days_left": 10, "launched": False}


def test_launch_today(client):
    today = date.today()

    response = client.get(f"/api/countdown?date={today.isoformat()}")

    assert response.status_code == 200
    assert response.get_json()["days_left"] == 0
    assert response.get_json()["launched"] is True


def test_past_launch(client):
    past = date.today() - timedelta(days=5)

    response = client.get(f"/api/countdown?date={past.isoformat()}")

    assert response.status_code == 200
    assert response.get_json()["days_left"] == 0
    assert response.get_json()["launched"] is True


@pytest.mark.parametrize("query", ["", "date=01-03-2027", "date=tomorrow", "date=2027-02-30"])
def test_missing_or_invalid_date_returns_400(client, query):
    response = client.get(f"/api/countdown?{query}")

    assert response.status_code == 400
