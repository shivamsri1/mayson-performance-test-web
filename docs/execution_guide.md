# Execution Guide

Step-by-step instructions for running performance tests in various scenarios.

---

## Quick Start

### 1. Verify Installation

```bash
python --version
pip list | grep -E "locust|python-dotenv|requests"
```

Expected output:
```
locust==2.24.1
python-dotenv==1.0.1
requests==2.31.0
```

### 2. Configure Environment

Edit `config/prod.env`:
```
BASE_URL=https://cc1fbde45ead-in-south-01.mayson.dev
ENV=prod
DB_URL=aws-1-ap-southeast-1.pooler.supabase.com
DB_PORT=5432
```

### 3. Add Test Users

Edit `data/users.json`:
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

### 4. Run Quick Test

```bash
locust -f locustfile.py --headless -u 10 -r 2 -t 60s --host https://cc1fbde45ead-in-south-01.mayson.dev
```

---

## Step-by-Step Execution Scenarios

### Scenario 1: Web UI Mode (Beginner)

**Best for:** Learning, ad-hoc testing, debugging

**Steps:**
1. Open terminal in project directory
2. Run:
   ```bash
   locust -f locustfile.py
   ```
3. Open browser to `http://localhost:8089`
4. Enter:
   - **Number of users:** 50
   - **Spawn rate:** 5 users/second
   - **Host:** `https://cc1fbde45ead-in-south-01.mayson.dev`
5. Click **Start** to begin test
6. Monitor real-time stats in web UI
7. Click **Stop** when complete
8. Download HTML report from UI

### Scenario 2: Headless Mode (CI/CD)

**Best for:** Automated testing, pipelines, background runs

**Command:**
```bash
locust -f locustfile.py --headless -u 100 -r 10 -t 30m --host https://cc1fbde45ead-in-south-01.mayson.dev --html reports/html/login_test.html --csv reports/csv/login_test
```

**Parameters:**
| Flag | Value | Description |
|------|-------|-------------|
| `--headless` | - | No web UI |
| `-u` | 100 | 100 concurrent users |
| `-r` | 10 | Spawn 10 users/second |
| `-t` | 30m | Run for 30 minutes |
| `--host` | URL | Target API |
| `--html` | path | HTML report output |
| `--csv` | prefix | CSV report output |

### Scenario 3: Single Test Class

**Best for:** Focused testing, debugging specific flows

**Example - Login only:**
```bash
locust -f locustfile.py MaysonLoginOnlyTest --headless -u 50 -r 5 -t 10m --host https://cc1fbde45ead-in-south-01.mayson.dev
```

**Available Classes:**
| Class | Use Case |
|-------|----------|
| `MaysonFullFlowTest` | Complete workflow |
| `MaysonLoginOnlyTest` | Auth only |
| `MaysonCollectionTest` | Collection APIs |
| `MaysonCrudTest` | CRUD operations |
| `MaysonDeploymentTest` | Deployment APIs |

### Scenario 4: Custom Duration with Ramp-up

**Best for:** Realistic load simulation

```bash
locust -f locustfile.py --headless -u 200 -r 5 -t 1h --run-time 10m --host https://cc1fbde45ead-in-south-01.mayson.dev --html reports/html/ramp_test.html
```

**Phases:**
1. **0-2min:** Ramp up to 200 users (5/sec)
2. **2-52min:** Steady load at 200 users
3. **52-60min:** Graceful shutdown

### Scenario 5: Distributed Testing (Docker)

**Best for:** High-scale load testing, multiple machines

**Step 1: Start Infrastructure**
```bash
docker-compose up -d
```

**Step 2: Verify Master is Running**
```bash
docker-compose ps
```

**Step 3: Access Web UI**
```
http://localhost:8089
```

**Step 4: Scale Workers**
```bash
# Add 3 more workers
docker-compose up -d --scale locust-worker=3
```

**Step 5: Run Load Test**
- Use web UI at port 8089, OR
```bash
locust -f locustfile.py --master -u 500 -r 25 -t 1h --host https://cc1fbde45ead-in-south-01.mayson.dev --expect-workers 3
```

**Step 6: Stop Services**
```bash
docker-compose down
```

---

## Docker Commands Reference

### Container Management

```bash
# Start all services
docker-compose up -d

# Start specific service
docker-compose up -d locust-master

# View logs
docker-compose logs -f

# View logs for specific service
docker-compose logs -f locust-master

# Stop all services
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

### Individual Container Operations

```bash
# Build image
docker build -f docker/Dockerfile -t locust-test .

# Run master manually
docker run -d --name locust-master -p 8089:8089 -v $(pwd):/app locust-test --master -f locustfile.py -H https://cc1fbde45ead-in-south-01.mayson.dev

# Run worker manually
docker run -d \
  --name locust-worker1 \
  -v $(pwd):/app \
  locust-test \
  --worker \
  --master-host=locust-master

# Check running containers
docker ps

# Execute command in container
docker exec -it locust-master /bin/sh

# Copy files from container
docker cp locust-master:/app/reports ./local_reports
```

### Troubleshooting Docker

```bash
# Check container status
docker-compose ps

# View container logs
docker-compose logs locust-master

# Check for port conflicts
netstat -an | grep 8089

# Restart Docker daemon (if needed)
# Windows: Restart Docker Desktop
# Linux: sudo systemctl restart docker

# Clean up Docker
docker system prune -a
docker volume prune
```

---

## Locust Command Reference

### Basic Syntax

```bash
locust -f <locustfile> [options]
```

### Common Options

| Option | Description | Example |
|--------|-------------|---------|
| `-f` | Locust file path | `-f locustfile.py` |
| `-h` | Show help | `-h` |
| `--host` | Target host | `--host https://api.example.com` |
| `-u` | Number of users | `-u 100` |
| `-r` | Spawn rate | `-r 10` |
| `-t` | Run duration | `-t 60s`, `-t 5m`, `-t 1h` |
| `--run-time` | Run time before auto-stop | `--run-time 10m` |
| `--headless` | Run without web UI | `--headless` |
| `--web-host` | Web UI host binding | `--web-host 0.0.0.0` |
| `--web-port` | Web UI port | `--web-port 8089` |
| `--html` | HTML report path | `--html reports.html` |
| `--csv` | CSV report prefix | `--csv reports/basename` |
| `--csv-full-history` | Full history CSV | `--csv-full-history` |
| `--stats-history` | Enable stats history | `--stats-history` |
| `--reset-stats` | Reset stats on spawn | `--reset-stats` |

### Advanced Options

```bash
locust -f locustfile.py --host=https://staging-api.example.com

# Custom web interface binding
locust -f locustfile.py --web-host=0.0.0.0 --web-port=8090

# Spawn users gradually
locust -f locustfile.py -u 1000 -r 1 --run-time 60m

# Use specific test class
locust -f locustfile.py MaysonLoginOnlyTest -u 50 -r 5

# Load test with step load (requires plugin)
locust -f locustfile.py \
  --headless \
  -u 1000 \
  -r 50 \
  -t 2h \
  --host https://api.example.com \
  --html reports/load_test.html
```

### Master/Worker Options

```bash
# Master node
locust -f locustfile.py --master

# Worker node
locust -f locustfile.py --worker --master-host=<master-ip>

# Specify number of expected workers
locust -f locustfile.py --master --expect-workers 4

# Master-bind host (default: * = all interfaces)
locust -f locustfile.py --master --master-bind-host=0.0.0.0

# Master-bind port (default: 5557)
locust -f locustfile.py --master --master-bind-port=5557
```

---

## Report Generation

### HTML Report
```bash
locust -f locustfile.py --headless -u 100 -t 30m --host https://cc1fbde45ead-in-south-01.mayson.dev --html reports/html/load_test.html
```

### CSV Report
```bash
locust -f locustfile.py --headless -u 100 -t 30m --host https://cc1fbde45ead-in-south-01.mayson.dev --csv reports/csv/basename
```

This creates:
- `reports/basename_stats.csv` - Request statistics
- `reports/basename_history.csv` - History statistics
- `reports/basename_failures.csv` - Failed requests
- `reports/basename_exceptions.csv` - Exception details

### Combined Report with History
```bash
locust -f locustfile.py \
  --headless \
  -u 100 \
  -r 10 \
  -t 30m \
  --host https://api.example.com \
  --html reports/report.html \
  --csv reports/basename \
  --stats-history
```

---

## Monitoring

### Prometheus Metrics

Start Prometheus:
```bash
docker run -d \
  --name prometheus \
  -p 9090:9090 \
  -v $(pwd)/monitoring/prometheus.yml:/etc/prometheus/prometheus.yml \
  prom/prometheus
```

Access: `http://localhost:9090`

### Key Metrics to Monitor

| Metric | Description | Alert Threshold |
|--------|-------------|-----------------|
| `locust_requests_per_second` | RPS | < 50 |
| `locust_fail_ratio` | Failure % | > 5% |
| `locust_response_time_p95` | 95th percentile | > 500ms |
| `locust_cpu_usage` | CPU utilization | > 80% |
| `locust_memory_usage` | Memory utilization | > 85% |

---

## Automation Scripts

### Bash Script (Linux/Mac)

```bash
#!/bin/bash
# run_load_test.sh

USERS=${1:-100}
DURATION=${2:-30m}
REPORT_DATE=$(date +%Y%m%d_%H%M%S)

locust -f locustfile.py --headless -u $USERS -r 10 -t $DURATION --host https://cc1fbde45ead-in-south-01.mayson.dev --html reports/html/${REPORT_DATE}_report.html --csv reports/csv/${REPORT_DATE}_stats --stats-history

echo "Report saved to reports/${REPORT_DATE}_report.html"
```

Usage:
```bash
chmod +x run_load_test.sh
./run_load_test.sh 200 1h
```

### PowerShell Script (Windows)

```powershell
# run_load_test.ps1

param(
    [int]$Users = 100,
    [string]$Duration = "30m"
)

$ReportDate = Get-Date -Format "yyyyMMdd_HHmmss"

& locust -f locustfile.py `
    --headless `
    -u $Users `
    -r 10 `
    -t $Duration `
    --host $env:BASE_URL `
    --html "reports/${ReportDate}_report.html" `
    --csv "reports/${ReportDate}_stats" `
    --stats-history

Write-Host "Report saved to reports/${ReportDate}_report.html"
```

Usage:
```powershell
.\run_load_test.ps1 -Users 200 -Duration 1h
```

---

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success (test completed normally) |
| 1 | Test interrupted by user |
| 2 | Test failed (system error) |
| 3 | Test failed (assertion error) |

---

## Next Steps

1. Review generated reports in `reports/` folder
2. Analyze slow endpoints in HTML report
3. Adjust user count based on target system's capacity
4. Set up automated runs using the scripts above
5. Configure alerting based on Prometheus metrics