def test_hello_with_name(client):
    response = client.get("/api/hello?name=Ada")

    assert response.status_code == 200
    assert response.get_json() == {"message": "Hello, Ada!"}


def test_hello_without_name_returns_400(client):
    response = client.get("/api/hello")

    assert response.status_code == 400
