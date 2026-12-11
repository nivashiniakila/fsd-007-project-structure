import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_public_entry_point(client):
    response = client.get("/")
    assert response.status_code == 200

def test_private_config_blocked(client):
    response = client.get("/config/settings.py")
    assert response.status_code == 404
