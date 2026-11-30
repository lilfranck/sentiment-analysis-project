
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert "Sentiment Analysis API is running!" in response.json()["message"]


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_analyze_positive():
    response = client.post(
        "/analyze",
        json={"text": "I really love this application!"}
    )

    assert response.status_code == 200
    assert response.json()["sentiment"] == "positive"


def test_analyze_negative():
    response = client.post(
        "/analyze",
        json={"text": "I hate this product!"}
    )

    assert response.status_code == 200
    assert response.json()["sentiment"] == "negative"


def test_analyze_empty_text():
    response = client.post(
        "/analyze",
        json={"text": ""}
    )

    assert response.status_code == 422
