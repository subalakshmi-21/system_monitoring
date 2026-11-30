"""Tests for the /system/info and /system/metrics endpoints."""

from fastapi.testclient import TestClient

from app.main import app
from app.services import metrics

client = TestClient(app)


def test_system_info_returns_expected_fields():
    response = client.get("/system/info")

    assert response.status_code == 200
    body = response.json()
    expected_keys = {
        "system",
        "node_name",
        "release",
        "machine",
        "python_version",
        "cpu_count",
    }
    assert expected_keys.issubset(body.keys())
    assert isinstance(body["cpu_count"], int)
    assert body["cpu_count"] > 0


def test_system_metrics_returns_expected_fields_and_ranges():
    response = client.get("/system/metrics")

    assert response.status_code == 200
    body = response.json()
    assert set(body.keys()) == {
        "cpu_usage_percent",
        "memory_usage_percent",
        "disk_usage_percent",
    }

    # Percentages must be realistic values, not just present.
    for key, value in body.items():
        assert isinstance(value, (int, float)), f"{key} should be numeric"
        assert 0 <= value <= 100, f"{key} should be between 0 and 100, got {value}"


def test_system_metrics_handles_psutil_failure(monkeypatch):
    """Error-path test: if psutil raises, the service layer should propagate
    a clear exception instead of silently returning bad data."""

    def broken_cpu_percent(*args, **kwargs):
        raise OSError("simulated psutil failure")

    monkeypatch.setattr(metrics.psutil, "cpu_percent", broken_cpu_percent)

    try:
        metrics.get_system_metrics()
        assert False, "Expected OSError to be raised"
    except OSError as exc:
        assert "simulated psutil failure" in str(exc)
