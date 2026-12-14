
import sqlite3
from pathlib import Path


# Define the database file location
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "system_metrics.db"


def create_database():
    """Create the database and metrics table if they do not exist."""

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS system_metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            cpu_usage REAL,
            memory_usage REAL,
            memory_total_gb REAL,
            memory_used_gb REAL,
            disk_usage REAL,
            disk_total_gb REAL,
            disk_used_gb REAL,
            process_count INTEGER
        )
    """)

    connection.commit()
    connection.close()


def save_metrics(metrics):
    """Save one system metrics reading into SQLite."""

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO system_metrics (
            timestamp,
            cpu_usage,
            memory_usage,
            memory_total_gb,
            memory_used_gb,
            disk_usage,
            disk_total_gb,
            disk_used_gb,
            process_count
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        metrics["timestamp"],
        metrics["cpu_usage_percent"],
        metrics["memory_usage_percent"],
        metrics["memory_total_gb"],
        metrics["memory_used_gb"],
        metrics["disk_usage_percent"],
        metrics["disk_total_gb"],
        metrics["disk_used_gb"],
        metrics["process_count"]
    ))

    connection.commit()
    connection.close()


def get_recent_metrics(limit=20):
    """Retrieve the most recent system metrics readings."""

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM system_metrics
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    records = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return records
