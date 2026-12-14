
import time

from monitor import collect_system_metrics
from database import create_database, save_metrics


def start_collection(interval=5):
    """Collect and save system metrics at regular intervals."""

    create_database()

    print("Automatic system monitoring started.")
    print(f"Collecting metrics every {interval} seconds.")
    print("Press Ctrl+C to stop.\n")

    try:
        while True:

            # Collect current system metrics
            metrics = collect_system_metrics()

            # Save metrics into SQLite
            save_metrics(metrics)

            print(
                f"[{metrics['timestamp']}] "
                f"CPU: {metrics['cpu_usage_percent']}% | "
                f"RAM: {metrics['memory_usage_percent']}% | "
                f"Disk: {metrics['disk_usage_percent']}% | "
                f"Processes: {metrics['process_count']}"
            )

            # Wait before the next collection
            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nAutomatic monitoring stopped.")


if __name__ == "__main__":
    start_collection(interval=5)
