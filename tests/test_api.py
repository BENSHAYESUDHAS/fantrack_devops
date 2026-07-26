from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_standings():
    response = client.get("/api/standings")
    assert response.status_code == 200