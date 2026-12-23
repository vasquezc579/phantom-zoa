from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["application"] == "Phantom Zoa"


def test_x_content_type_options():
    response = client.get("/health")

    assert response.headers["X-Content-Type-Options"] == "nosniff"


def test_x_frame_options():
    response = client.get("/health")

    assert response.headers["X-Frame-Options"] == "DENY"


def test_referrer_policy():
    response = client.get("/health")

    assert response.headers["Referrer-Policy"] == (
        "strict-origin-when-cross-origin"
    )


def test_cache_control():
    response = client.get("/health")

    assert response.headers["Cache-Control"] == "no-store"