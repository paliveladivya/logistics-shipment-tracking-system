from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_unauthorized_profile():
    response = client.get("/auth/me")
    assert response.status_code == 401


def test_unauthorized_customers():
    response = client.get("/customers/")
    assert response.status_code == 401


def test_unauthorized_shipments():
    response = client.get("/shipments/")
    assert response.status_code == 401


def test_invalid_registration():
    response = client.post(
        "/auth/register",
        json={
            "full_name": "Test User",
            "email": "invalid-email",
            "password": "123"
        }
    )
    assert response.status_code == 422