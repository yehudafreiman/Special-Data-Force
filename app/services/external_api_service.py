from pathlib import Path
import json
import requests


def load_external_data(url):
    response = requests.get(url)
    return response.json()


def save_to_json_file(data):
    """'(__file__)'         -> this file,
    '.parent.parent.parent' -> back to root directory,
    '/"data"/"events.json'  -> go to correct file"""
    file_path = Path(__file__).parent.parent.parent/"data"/"events.json"
    with open(file_path, "w") as file:
        json.dump(data, file, indent=2)
    return True






