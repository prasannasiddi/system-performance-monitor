
from fastapi import FastAPI
from monitor import collect_system_metrics, get_top_processes
from database import create_database, save_metrics, get_recent_metrics


# Create the database when the API starts
create_database()


# Create the FastAPI application
app = FastAPI(
    title="System Performance Monitoring API",
    description="API for monitoring Windows system performance",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "System Performance Monitoring API is running"
    }


@app.get("/metrics")
def get_metrics():
    return collect_system_metrics()


@app.get("/processes")
def get_processes():
    return get_top_processes()


@app.post("/collect")
def collect_and_save_metrics():

    # Collect current system metrics
    metrics = collect_system_metrics()

    # Save them in SQLite
    save_metrics(metrics)

    return {
        "message": "System metrics collected and saved successfully",
        "data": metrics
    }


@app.get("/history")
def get_metrics_history(limit: int = 20):

    # Retrieve historical readings
    records = get_recent_metrics(limit)

    return {
        "total_records": len(records),
        "history": records
    }
