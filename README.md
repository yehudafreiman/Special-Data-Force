# Special-Data-Force

## Overview

A FastAPI service that fetches Chicago crime events from the City of Chicago Open Data Portal and stores them locally in JSON format.

**Data Source:** https://data.cityofchicago.org/resource/ijzp-q8t2.json

## Quick Start

**Install dependencies:**
```bash
pip install -r requirements.txt
```

**Run:**
```bash
cd app
uvicorn main:app --reload
```

**Check:**
```bash
curl -X POST http://localhost:8000/saveEventsToFile
```

## What Data is Collected

Each API call fetches the latest 20 crime events with detailed information:

- **Event Details**: Case number, date, time
- **Crime Info**: Type (theft, battery, narcotics, etc.), description
- **Location**: Address block, GPS coordinates, location type
- **Status**: Arrest made (yes/no), domestic incident (yes/no)
- **Administrative**: District, beat, ward, community area

**Output:** Data saved to `data/events.json` in formatted JSON

## API Endpoints

- **POST /saveEventsToFile** - Fetch and save latest 20 crime events

