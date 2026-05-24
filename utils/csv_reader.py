import csv
import os

def read_csv_data(file_path):
    """
    Utility to read rows from a CSV file.
    Useful for data-driven performance testing with dynamic CSV files.
    """
    rows = []
    try:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        full_path = os.path.join(base_dir, file_path)
        with open(full_path, mode='r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                rows.append(row)
    except Exception as e:
        print(f"Error reading CSV file at {file_path}: {e}")
    return rows
