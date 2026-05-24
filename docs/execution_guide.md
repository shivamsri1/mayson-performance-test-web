# Execution Guide

This document describes how to execute the performance tests in different environments, configure loads, and output metrics.

## 1. Local CLI Web Mode
Starts a web dashboard where concurrency can be adjusted visually:
```bash
locust -f locustfile.py
```
Open your browser at `http://localhost:8089`.

## 2. Using Runner Script
Uses a simple python command that automatically configures log folders and saves output statistics directly into standard report formats:
```bash
python run.py
```

## 3. Headless Mode (No UI)
Ideal for scheduled execution, pipelines, or command-line scripting:
```bash
locust -f locustfile.py --headless -u 10 -r 2 -t 5m --html reports/html/report.html --csv reports/csv/results
```
- `-u`: Total Concurrent Users.
- `-r`: Spawn rate (users per second).
- `-t`: Duration of the test.

## 4. Containerized Execution (Docker)
Spins up a single master locust server, dynamic background workers, and prometheus/grafana services concurrently:
```bash
cd docker
docker-compose up -d
```
Access points:
- Locust Master Web UI: `http://localhost:8089`
- Prometheus Dashboard: `http://localhost:9090`
