# System Health Monitoring API

[![CI](https://github.com/subalakshmi-21/devOps_project_1/actions/workflows/ci.yml/badge.svg)](https://github.com/subalakshmi-21/devOps_project_1/actions/workflows/ci.yml)

A small FastAPI application that exposes system health and resource-usage
information through REST endpoints. Built as a learning project to practice
Python backend development alongside Git, GitHub Actions, Docker, Terraform,
Kubernetes, and monitoring (see "Roadmap" below).

## Features

| Endpoint          | Method | Purpose                                 |
|-------------------|--------|------------------------------------------|
| `/`               | GET    | Welcome message                         |
| `/health`         | GET    | Application health status                |
| `/system/info`    | GET    | Basic system information (OS, CPU count) |
| `/system/metrics` | GET    | Live CPU, memory and disk usage percent  |

Interactive API docs (Swagger UI) are available at `/docs` once the app is
running, and ReDoc at `/redoc`.

## Project structure

```text
devOps_project_1/
├── app/
│   ├── __init__.py
│   ├── main.py            # FastAPI app instance, root/health routes
│   ├── config.py          # Environment-variable based configuration
│   ├── routes/
│   │   ├── __init__.py
│   │   └── system.py      # /system/info and /system/metrics endpoints
│   └── services/
│       ├── __init__.py
│       └── metrics.py     # psutil/platform logic (no HTTP concerns)
├── tests/
│   ├── __init__.py
│   ├── test_health.py
│   └── test_metrics.py
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

Routes stay thin (HTTP-only); the `services` layer holds the actual logic,
so it can be unit-tested directly and reused if the data source changes.

## Prerequisites

- Python 3.11+ (tested with 3.14)
- Git

## Setup

```powershell
# From the repository root
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Copy the example environment file and adjust values if needed:

```powershell
Copy-Item .env.example .env
```

## Configuration

The app reads configuration from environment variables (optionally loaded
from a local `.env` file via `python-dotenv`). See `.env.example` for the
full list:

| Variable      | Default       | Purpose                                 |
|---------------|---------------|------------------------------------------|
| `APP_NAME`    | `system-monitor` | Returned in `/health`                 |
| `APP_VERSION` | `1.0.0`       | Returned in `/health` and API docs        |
| `LOG_LEVEL`   | `INFO`        | Python logging level                     |
| `HOST`        | `127.0.0.1`   | Reserved for future use (Docker/K8s)      |
| `PORT`        | `8000`        | Reserved for future use (Docker/K8s)      |

`.env` is git-ignored — never commit real secrets. `.env.example` documents
the expected keys without real values.

## Running the app

```powershell
uvicorn app.main:app --reload
```

Then visit:

- http://127.0.0.1:8000/ — welcome message
- http://127.0.0.1:8000/health — health status
- http://127.0.0.1:8000/system/info — system info
- http://127.0.0.1:8000/system/metrics — live CPU/RAM/disk usage
- http://127.0.0.1:8000/docs — interactive Swagger UI

## Running tests

```powershell
pytest -v
```

## Roadmap

This project is built in phases to practice the full DevOps toolchain:

1. **Python/FastAPI** — this application (current phase)
2. **Git & GitHub** — version control, branches, pull requests
3. **GitHub Actions** — CI workflow to install dependencies and run tests
4. **Docker** — containerize the application
5. **Terraform** — provision infrastructure as code
6. **Kubernetes** — deploy via Minikube/Kind with Deployments and Services
7. **Monitoring** — health checks, logging, Prometheus/Grafana
