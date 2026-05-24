import json
import os

def load_json_data(file_path):
    """Reads and returns JSON data from a file."""
    try:
        # Resolve path relative to project root
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        full_path = os.path.join(base_dir, file_path)
        with open(full_path, 'r') as file:
            return json.load(file)
    except Exception as e:
        print(f"Error loading {file_path}: {e}")
        return []

def get_users_list():
    """Returns a list of users from users.json."""
    return load_json_data("data/users.json")
