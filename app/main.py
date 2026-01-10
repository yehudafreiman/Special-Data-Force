from fastapi import FastAPI
from services.external_api_service import load_external_data, save_to_json_file

app = FastAPI()


@app.post("/saveEventsToFile")
def save_events_to_file():
    """Download Chicago events data and save to JSON file."""
    events_data = load_external_data(
        "https://data.cityofchicago.org/resource/ijzp-q8t2.json?$limit=20"
    )
    save_to_json_file(events_data)
    return {"message": "Events saved successfully"}

