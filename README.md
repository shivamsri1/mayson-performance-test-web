# Mayson Performance Testing Framework

A simple, beginner-friendly API Performance Testing Framework built using Python and Locust. This framework simulates user load on the Mayson platform APIs following a specific sequential workflow.

## Features
- **Simple & Modular Structure**: Cleanly separates configuration, data, payloads, APIs, and tests.
- **Dynamic Data Handling**: Automatically captures and re-uses authentication tokens, workspace IDs, and collection IDs across requests.
- **Data-Driven**: Easily test multiple users by adding them to `data/users.json`.
- **Easy Reporting**: Automatically generates HTML and CSV reports.
- **Beginner-Friendly**: Avoids complex asynchronous code or advanced Python patterns.

## Prerequisites
1. Install Python 3.8 or higher.
2. Ensure `pip` is installed.

## Installation Steps

1. **Navigate to the framework folder**:
   ```bash
   cd mayson-performance-test1
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up Environment**:
   Copy the `.env` sample file to `config/prod.env` if you need to modify the base URL.
   *(By default, it uses the hardcoded base URL from `settings.py` if not present)*

4. **Add Test Data**:
   Open `data/users.json` and add valid user credentials for testing.

## How to Run Tests

### Method 1: Using the CLI (Web Interface)
Run the following command to start Locust's web interface:
```bash
locust -f locustfile.py
```
Then, open your browser and go to `http://localhost:8089`. Enter the number of concurrent users and spawn rate, then start the test.

### Method 2: Using the Helper Script
For convenience, you can run the helper script which automatically configures report generation:
```bash
python run.py
```

### Method 3: Headless Mode (No UI)
To run the tests without the web interface (e.g., in CI/CD pipelines):
```bash
locust -f locustfile.py --headless -u 10 -r 2 -t 1m --html reports/html/report.html --csv reports/csv/results
```
*(This simulates 10 users, adding 2 users per second, running for 1 minute).*

## Project Structure
- `config/`: Environment variables and settings.
- `apis/`: API endpoint definitions.
- `payloads/`: Request body configurations.
- `tests/`: Individual API request functions.
- `utils/`: Helper functions, logging, and standard headers.
- `data/`: JSON files containing test data.
- `reports/`: Test execution logs and result reports.
