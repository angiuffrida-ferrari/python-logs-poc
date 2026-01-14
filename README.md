# Loki Logs POC

A proof-of-concept application demonstrating logging to Grafana Loki from a Python application.

## Components

- **Grafana**: Visualization and monitoring dashboard
- **Loki**: Log aggregation system
- **Python App**: Sample application that generates and sends logs to Loki

## Prerequisites

- Docker and Docker Compose
- Python 3.12+
- pip or uv for Python package management

## Setup

1. **Install Python dependencies:**

```bash
pip install -e .
# or with uv:
uv pip install -e .
```

2. **Start Grafana and Loki:**

```bash
docker-compose up -d
```

3. **Wait for services to be ready (about 10-15 seconds)**

4. **Run the sample application:**

```bash
python main.py
```

## Accessing the Services

- **Grafana UI**: http://localhost:3000
  - Username: admin
  - Password: admin (default, can be changed on first login)
  - Loki datasource is pre-configured

- **Loki API**: http://localhost:3100

## Viewing Logs in Grafana

1. Open Grafana at http://localhost:3000
2. Navigate to "Explore" (compass icon in the left sidebar)
3. Select "Loki" as the datasource
4. Use LogQL queries to filter logs, for example:
   - `{application="loki-logs-poc"}` - All logs from the POC app
   - `{application="loki-logs-poc"} |= "error"` - Filter for error messages
   - `{application="loki-logs-poc", environment="development"}` - Filter by labels

## Stopping the Services

```bash
# Stop the Python app (Ctrl+C)

# Stop and remove containers
docker-compose down

# Stop and remove containers with volumes
docker-compose down -v
```

## Project Structure

- `main.py` - Sample Python application that generates logs
- `docker-compose.yml` - Docker Compose configuration for Grafana and Loki
- `loki-config.yaml` - Loki configuration
- `grafana-datasources.yml` - Grafana datasource provisioning
- `pyproject.toml` - Python project configuration

## Customization

You can modify the log messages, frequency, and labels in `main.py` to simulate different logging scenarios.