"""Tests for the root and health-check endpoints."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_read_root_returns_welcome_message():
    response = client.get("/")

    assert response.status_code == 200
    body = response.json()
    assert "message" in body
    assert body["message"] == "Welcome to the System Health Monitoring API"


def test_health_check_returns_healthy_status():
    response = client.get("/health")

    assert response.status_code == 200
    body = response.json()
    assert body == {
        "status": "healthy",
        "application": "system-monitor",
        "version": "1.0.0",
    }


def test_unknown_route_returns_404():
    """Error-path test: hitting a route that does not exist should fail cleanly."""
    response = client.get("/does-not-exist")

    assert response.status_code == 404
