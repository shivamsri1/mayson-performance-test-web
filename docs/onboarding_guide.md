# Mayson Performance Testing Framework

A beginner-friendly API load testing framework built with Python and Locust.

---

## Project Structure

```
mayson-performance-test-web/
├── apis/
│   └── endpoints.py          # API endpoint definitions
├── config/
│   ├── dev.env               # Development environment variables
│   ├── prod.env              # Production environment variables
│   └── settings.py           # Configuration settings
├── data/
│   └── users.json            # Test user credentials
├── docker/
│   ├── Dockerfile             # Docker image for Locust
│   └── docker-compose.yml     # Docker Compose for distributed testing
├── monitoring/
│   ├── grafana_dashboard.json # Grafana dashboard config
│   ├── locust_exporter.yml   # Prometheus exporter config
│   └── prometheus.yml        # Prometheus configuration
├── payloads/
│   ├── auth_payloads.py       # Authentication request payloads
│   ├── collection_payloads.py # Collection API payloads
│   ├── crud_payloads.py       # CRUD API payloads
│   └── deployment_payloads.py # Deployment API payloads
├── reports/                   # Test results (HTML, CSV, logs)
├── tasks/                     # Individual Locust task files
│   ├── locustfile_auth.py
│   ├── locustfile_collection.py
│   ├── locustfile_crud.py
│   ├── locustfile_deployment.py
│   └── locustfile_full_flow.py
├── tests/                     # Test sequences
│   ├── auth_test.py
│   ├── collection_test.py
│   ├── crud_test.py
│   ├── deployment_test.py
│   └── full_flow_test.py
├── utils/                     # Utility modules
│   ├── headers.py             # HTTP headers helper
│   ├── helpers.py             # Helper functions
│   ├── logger.py              # Logging configuration
│   └── token_manager.py       # Token management for virtual users
├── locustfile.py              # Main Locust entry point
├── README.md                  # This file
└── requirements.txt           # Python dependencies
```

---

## Prerequisites

- Python 3.8 or higher
- Docker and Docker Compose (for Docker-based execution)
- pip for Python package installation

---

## Installation

### 1. Clone or Navigate to the Project

```bash
cd mayson-performance-test-web
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

Edit the configuration files in `config/`:
- `prod.env` - Production settings (default)
- `dev.env` - Development settings

Set your target API URL in `config/prod.env`:
```
BASE_URL=https://your-api-endpoint.mayson.dev
ENV=prod
```

### 4. Add Test Users

Edit `data/users.json` with your test credentials:

```json
[
  {
    "email_id": "user1@example.com",
    "password": "password123"
  },
  {
    "email_id": "user2@example.com",
    "password": "password456"
  }
]
```

---

## Locust Commands

### Basic Commands

#### Run with Web Interface
```bash
locust -f locustfile.py
```
Then open: `http://localhost:8089`

#### Headless Mode (No UI)
```bash
locust -f locustfile.py --headless -u 100 -r 10 -t 60s --host https://cc1fbde45ead-in-south-01.mayson.dev
```

#### Generate HTML Report
```bash
locust -f locustfile.py --headless -u 100 -r 10 -t 300s --host https://cc1fbde45ead-in-south-01.mayson.dev --html reports/login_test.html
```

#### Generate CSV Report
```bash
locust -f locustfile.py --headless -u 100 -r 10 -t 300s --host https://cc1fbde45ead-in-south-01.mayson.dev --csv reports/csv/login_test
```

#### Combined HTML + CSV + Stats History
```bash
locust -f locustfile.py --headless -u 100 -r 10 -t 300s --host https://cc1fbde45ead-in-south-01.mayson.dev --html reports/html/login_test.html --csv reports/csv/login_test --stats-history
```

### Run Specific Test Class

```bash
# Login only
locust -f locustfile.py MaysonLoginOnlyTest --headless -u 50 -r 5 -t 120s --host https://cc1fbde45ead-in-south-01.mayson.dev

# Collection APIs
locust -f locustfile.py MaysonCollectionTest --headless -u 50 -r 5 -t 120s --host https://cc1fbde45ead-in-south-01.mayson.dev

# CRUD APIs
locust -f locustfile.py MaysonCrudTest --headless -u 50 -r 5 -t 120s --host https://cc1fbde45ead-in-south-01.mayson.dev

# Deployment APIs
locust -f locustfile.py MaysonDeploymentTest --headless -u 50 -r 5 -t 120s --host https://cc1fbde45ead-in-south-01.mayson.dev

# Full flow
locust -f locustfile.py MaysonFullFlowTest --headless -u 50 -r 5 -t 120s --host https://cc1fbde45ead-in-south-01.mayson.dev
```

### Parameter Reference

| Parameter | Description | Example |
|-----------|-------------|---------|
| `-f` | Locust file path | `-f locustfile.py` |
| `-u` | Number of concurrent users | `-u 100` |
| `-r` | Spawn rate (users/second) | `-r 10` |
| `-t` | Run duration | `-t 60s`, `-t 5m`, `-t 1h` |
| `--headless` | Run without web UI | `--headless` |
| `--host` | Target host URL | `--host https://cc1fbde45ead-in-south-01.mayson.dev` |
| `--html` | Output HTML report path | `--html reports/html/login_test.html` |
| `--csv` | Output CSV prefix | `--csv reports/csv/login_test` |
| `--stats-history` | Enable stats history | `--stats-history` |

---

## Docker Commands

### Using Docker Compose (Recommended for distributed testing)

#### Start All Services (Master + Workers + Monitoring)
```bash
docker-compose up -d
```

#### View Logs
```bash
docker-compose logs -f
```

#### Stop All Services
```bash
docker-compose down
```

### Individual Container Commands

#### Build Docker Image
```bash
docker build -f docker/Dockerfile -t locust-test .
```

#### Run Master Node
```bash
docker run -d --name locust-master -p 8089:8089 -v $(pwd):/app locust-test --master -f locustfile.py -H https://cc1fbde45ead-in-south-01.mayson.dev
```

#### Run Worker Node
```bash
docker run -d \
  --name locust-worker1 \
  -v $(pwd):/app \
  locust-test \
  --worker --master-host=locust-master
```

#### Run Worker with Specific Count
```bash
docker run -d \
  --name locust-worker2 \
  -v $(pwd):/app \
  locust-test \
  --worker --master-host=locust-master --expect-workers 2
```

### Monitoring Commands

#### Start Prometheus
```bash
docker run -d \
  --name prometheus \
  -p 9090:9090 \
  -v $(pwd)/monitoring/prometheus.yml:/etc/prometheus/prometheus.yml \
  prom/prometheus
```

#### Access Prometheus
- URL: `http://localhost:9090`

---

## Test Classes Available

| Class | Description | Workflow |
|-------|-------------|----------|
| `MaysonFullFlowTest` | Complete end-to-end test | Login → Workspace → CRUD → Collection → Deploy |
| `MaysonLoginOnlyTest` | Authentication only | Login only |
| `MaysonCollectionTest` | Collection APIs | Login → Workspace → Create → Update → Assign DB |
| `MaysonCrudTest` | CRUD operations | Login → CRUD create |
| `MaysonDeploymentTest` | Deployment APIs | Login → Create → Deploy |

---

## Configuration

### Environment Variables (config/prod.env)

```
BASE_URL=https://cc1fbde45ead-in-south-01.mayson.dev
DB_URL=aws-1-ap-southeast-1.pooler.supabase.com
DB_NAME=postgres
DB_USERNAME=postgres.yjwfnrdyfciazzzbnvtj
DB_PASSWORD=SHivam@9988
DB_PORT=5432
ENV=prod
```

### Test Users (data/users.json)

```json
[
  {
    "email_id": "shivam.srivastava+1@novostack.com",
    "password": "Pass@9988"
  },
  {
    "email_id": "shivam.srivastava+2@novostack.com",
    "password": "Pass@9988"
  }
]
```

---

## Common Workflows

### 1. Quick Smoke Test (5 minutes)
```bash
locust -f locustfile.py --headless -u 10 -r 2 -t 5m --host https://cc1fbde45ead-in-south-01.mayson.dev
```

### 2. Load Test (30 minutes)
```bash
locust -f locustfile.py --headless -u 100 -r 10 -t 30m --host https://cc1fbde45ead-in-south-01.mayson.dev --html reports/html/login_test.html
```

### 3. Stress Test (1 hour)
```bash
locust -f locustfile.py --headless -u 500 -r 50 -t 1h --host https://cc1fbde45ead-in-south-01.mayson.dev --csv reports/csv/stress_test --stats-history
```

### 4. Distributed Load Test (Docker)
```bash
# Start master and 3 workers
docker-compose up -d --scale locust-worker=3
# Access web UI at http://localhost:8089
```

### 5. Run Full Flow Test
```bash
locust -f locustfile.py MaysonFullFlowTest --headless -u 50 -r 5 -t 30m --host https://cc1fbde45ead-in-south-01.mayson.dev --html reports/html/full_flow.html --csv reports/csv/full_flow --stats-history
```

---

## Report Interpretation

### Key Metrics

- **RPS (Requests Per Second)** - Throughput capacity
- **Failure Rate** - Percentage of failed requests
- **Average Response Time** - Typical latency
- **95th/99th Percentile** - Worst case response times

### HTML Report Sections

1. **Statistics** - Overall request statistics
2. **Charts** - Response time over time
3. **Failures** - Failed request details
4. **Exceptions** - Exception stack traces
5. **History** - Stats history (if enabled)

---

## Troubleshooting

### "Connection refused" errors
- Check if target API is accessible: `https://cc1fbde45ead-in-south-01.mayson.dev`
- Verify BASE_URL in config/prod.env
- Check firewall/network settings

### "No users found" error
- Ensure data/users.json exists with valid JSON
- Verify JSON format is valid (no trailing commas)
- Check file encoding is UTF-8

### Docker build failures
- Ensure Docker daemon is running
- Check if port 8089 is not in use
- Try: `docker system prune -a`

### Out of memory errors
- Reduce number of concurrent users (-u)
- Increase spawn rate slowly (-r)
- Use distributed testing with workers

---

## Getting Help

1. Check the web UI at `http://localhost:8089` for live stats
2. Review generated HTML reports in `reports/` folder
3. Check Docker logs: `docker-compose logs -f locust-master`