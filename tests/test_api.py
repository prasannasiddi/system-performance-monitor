
import sys
from pathlib import Path

from fastapi.testclient import TestClient

# Add src folder to Python path
sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from api import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == (
        "System Performance Monitoring API is running"
    )


def test_metrics_endpoint():
    response = client.get("/metrics")

    assert response.status_code == 200

    data = response.json()

    assert "cpu_usage_percent" in data
    assert "memory_usage_percent" in data
    assert "disk_usage_percent" in data
    assert "process_count" in data


def test_processes_endpoint():
    response = client.get("/processes")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_collect_endpoint():
    response = client.post("/collect")

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == (
        "System metrics collected and saved successfully"
    )
    assert "data" in data


def test_history_endpoint():
    response = client.get("/history?limit=20")

    assert response.status_code == 200

    data = response.json()

    assert "total_records" in data
    assert "history" in data
    assert isinstance(data["history"], list)
