from pathlib import Path
import json
import requests


def load_external_data(url):
    response = requests.get(url)
    return response.text


def save_to_json_file(data):
    """'(__file__)'         -> this file,
    '.parent.parent.parent' -> back to root directory,
    '/"data"/"events.json'  -> go to correct file"""
    file_path = Path(__file__).parent.parent.parent/"data"/"events.json"
    with open(file_path, "w") as file:
        file.write(json.dumps(data))
    return True


events_data = load_external_data("https://data.cityofchicago.org/resource/ijzp-q8t2.json?$limit=20")
save_to_json_file(events_data)




