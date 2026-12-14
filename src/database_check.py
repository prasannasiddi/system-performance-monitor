
from monitor import collect_system_metrics
from database import create_database, save_metrics, get_recent_metrics


# Create database
create_database()

# Collect current system information
metrics = collect_system_metrics()

# Save the information
save_metrics(metrics)

# Retrieve saved information
records = get_recent_metrics()

print("\n===== SAVED SYSTEM METRICS =====")

for record in records:
    print(record)
