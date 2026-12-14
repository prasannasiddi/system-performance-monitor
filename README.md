

\# System Performance Monitoring \& Analytics Platform



A Python-based Windows system monitoring application that collects CPU, memory, disk and process information, stores historical metrics, and displays system performance through an interactive dashboard.


## Live Demo

- **Live Dashboard:** [System Performance Monitoring Dashboard](https://system-performance-monitor-ifzxzkvz4r4dbju7ywddg9.streamlit.app/)
- **REST API:** [System Performance Monitoring API](https://system-performance-monitor-api.onrender.com)
- **API Documentation:** [FastAPI Swagger UI](https://system-performance-monitor-api.onrender.com/docs)

The deployed dashboard retrieves live system metrics from the hosted Render API. The hosted API monitors its Linux server, while running the monitoring application locally on Windows allows monitoring of the local system.


\## Features



\- Monitor CPU utilization.

\- Track RAM usage and memory consumption.

\- Monitor disk usage of the C: drive.

\- Count running processes.

\- Identify the top five memory-consuming processes.

\- Expose system metrics through REST API endpoints.

\- Store historical performance data in SQLite.

\- Automatically refresh the Streamlit dashboard.

\- Visualize historical CPU and memory usage.

\- Display alerts when resource usage exceeds configured thresholds.

\- Run automated tests using Pytest.



\## Technology Stack



\- Python

\- Psutil

\- FastAPI

\- SQLite

\- Pandas

\- Streamlit

\- Matplotlib

\- Pytest



\## Project Structure



```text

system-performance-monitor/

│

├── src/

│   ├── monitor.py

│   ├── collector.py

│   ├── database.py

│   ├── api.py

│   ├── dashboard.py

│   └── database\_check.py

│

├── tests/

│   ├── test\_api.py

│   ├── test\_database.py

│   └── test\_monitor.py

│

├── requirements.txt

├── .gitignore

└── README.md

```



\## Installation



\### 1. Clone the repository



```bash

git clone <YOUR\_GITHUB\_REPOSITORY\_URL>

cd system-performance-monitor

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

.venv\\Scripts\\activate

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\## Running the Application



\### Start the system metrics collector



```bash

python src\\collector.py

```



\### Start the REST API



Open another terminal:



```bash

uvicorn api:app --reload --app-dir src

```



API documentation:



http://127.0.0.1:8000/docs



\### Start the dashboard



Open another terminal:



```bash

streamlit run src\\dashboard.py

```



\## API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | / | API health message |

| GET | /metrics | Current system metrics |

| GET | /processes | Top memory-consuming processes |

| POST | /collect | Collect and save metrics |

| GET | /history | Retrieve historical metrics |



\## Running Tests



```bash

pytest -v

```



The project currently includes 10 automated tests covering monitoring, database operations and API endpoints.



\## Current Project Status



Core monitoring, API, database, dashboard and automated testing functionality have been implemented.



\## Author



Siddi Prasanna Lakshmi



