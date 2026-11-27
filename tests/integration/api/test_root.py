from fastapi.testclient import TestClient
from src.api.app import app


def test_root(api_client):
    response = api_client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Hello": "World"}
