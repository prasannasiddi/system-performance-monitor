
import sys
from pathlib import Path

# Add src folder to Python path
sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from monitor import collect_system_metrics


def test_collect_system_metrics_returns_dictionary():
    metrics = collect_system_metrics()

    assert isinstance(metrics, dict)


def test_collect_system_metrics_has_required_fields():
    metrics = collect_system_metrics()

    required_fields = [
        "timestamp",
        "cpu_usage_percent",
        "memory_usage_percent",
        "memory_total_gb",
        "memory_used_gb",
        "disk_usage_percent",
        "disk_total_gb",
        "disk_used_gb",
        "process_count"
    ]

    for field in required_fields:
        assert field in metrics


def test_resource_usage_values_are_valid():
    metrics = collect_system_metrics()

    assert 0 <= metrics["cpu_usage_percent"] <= 100
    assert 0 <= metrics["memory_usage_percent"] <= 100
    assert 0 <= metrics["disk_usage_percent"] <= 100
    assert metrics["memory_total_gb"] > 0
    assert metrics["disk_total_gb"] > 0
    assert metrics["process_count"] >= 0
