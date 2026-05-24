import os
import subprocess
from datetime import datetime

def get_report_dirs():
    """Create date-wise report directories and return paths."""
    date_str = datetime.now().strftime("%Y-%m-%d")
    base_dir = os.path.join("reports", date_str)
    html_dir = os.path.join(base_dir, "html")
    csv_dir = os.path.join(base_dir, "csv")
    logs_dir = os.path.join(base_dir, "logs")
    
    os.makedirs(html_dir, exist_ok=True)
    os.makedirs(csv_dir, exist_ok=True)
    os.makedirs(logs_dir, exist_ok=True)
    
    return base_dir, html_dir, csv_dir, logs_dir

def run_locust():
    """
    A simple script to run locust tests programmatically.
    This makes it easier for beginners to execute the framework.
    """
    print("Starting Locust Performance Tests...")
    
    base_dir, html_dir, csv_dir, logs_dir = get_report_dirs()
    print(f"Reports will be saved to: {base_dir}")
    
    timestamp = datetime.now().strftime("%H-%M-%S")
    html_report = os.path.join(html_dir, f"report_{timestamp}.html")
    csv_report = os.path.join(csv_dir, f"results_{timestamp}")
    
    command = [
        "locust",
        "-f", "locustfile.py",
        "--html", html_report,
        "--csv", csv_report
    ]
    
    print(f"Executing command: {' '.join(command)}")
    print("Open http://localhost:8089 in your browser to view the Locust Web UI.")
    
    try:
        subprocess.run(command, shell=True)
    except KeyboardInterrupt:
        print("\nTest execution stopped by user.")

if __name__ == "__main__":
    run_locust()
