from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_query_happy_path():
    response = client.post("/query", json={"question": "What is attention in transformers?"})
    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert "sources" in data


def test_query_invalid_input():
    response = client.post("/query", json={"question": "hi"})  # too short, min_length=3... use ""
    # question shorter than min_length triggers 422
    response = client.post("/query", json={})
    assert response.status_code == 422