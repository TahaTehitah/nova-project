import pytest

from app import create_app


@pytest.fixture
def client():
    """A fake browser: client.get("/health") calls the app without starting a server."""
    app = create_app()
    app.testing = True
    return app.test_client()
