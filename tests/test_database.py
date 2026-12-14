
import sys
from pathlib import Path

# Add src folder to Python path
sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

import database


def test_create_database(tmp_path, monkeypatch):
    test_db = tmp_path / "test_metrics.db"

    monkeypatch.setattr(database, "DB_PATH", test_db)

    database.create_database()

    assert test_db.exists()


def test_save_and_retrieve_metrics(tmp_path, monkeypatch):
    test_db = tmp_path / "test_metrics.db"

    monkeypatch.setattr(database, "DB_PATH", test_db)

    database.create_database()

    metrics = {
        "timestamp": "2026-12-14 19:00:00",
        "cpu_usage_percent": 25.0,
        "memory_usage_percent": 70.0,
        "memory_total_gb": 16.0,
        "memory_used_gb": 11.2,
        "disk_usage_percent": 80.0,
        "disk_total_gb": 280.0,
        "disk_used_gb": 224.0,
        "process_count": 300
    }

    database.save_metrics(metrics)

    records = database.get_recent_metrics()

    assert len(records) == 1
    assert records[0]["cpu_usage"] == 25.0
    assert records[0]["memory_usage"] == 70.0
    assert records[0]["process_count"] == 300
