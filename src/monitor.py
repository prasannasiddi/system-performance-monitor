
import psutil
import os
from datetime import datetime

def collect_system_metrics():
    """Collect CPU, memory, disk and process information."""

    # CPU usage percentage
    cpu_usage = psutil.cpu_percent(interval=1)

    # RAM usage information
    memory = psutil.virtual_memory()

    # Disk usage information for C drive
    disk_path = "C:\\" if os.name == "nt" else "/"
    disk = psutil.disk_usage(disk_path)

    # Number of currently running processes
    process_count = len(psutil.pids())

    # Store all metrics in a dictionary
    metrics = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu_usage_percent": cpu_usage,
        "memory_usage_percent": memory.percent,
        "memory_total_gb": round(memory.total / (1024 ** 3), 2),
        "memory_used_gb": round(memory.used / (1024 ** 3), 2),
        "disk_usage_percent": disk.percent,
        "disk_total_gb": round(disk.total / (1024 ** 3), 2),
        "disk_used_gb": round(disk.used / (1024 ** 3), 2),
        "process_count": process_count
    }

    return metrics


def get_top_processes(limit=5):
    """Find the processes using the most memory."""

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "memory_percent"]
    ):
        try:
            processes.append(process.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(
        key=lambda process: process["memory_percent"] or 0,
        reverse=True
    )

    return processes[:limit]


if __name__ == "__main__":

    system_metrics = collect_system_metrics()

    print("\n===== SYSTEM PERFORMANCE MONITOR =====")

    for key, value in system_metrics.items():
        print(f"{key}: {value}")

    print("\n===== TOP 5 MEMORY-USING PROCESSES =====")

    for process in get_top_processes():
        print(process)
