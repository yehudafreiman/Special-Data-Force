# Special-Data-Force

install dependencies: 
pip install -r requirements.txt

run:
uvicorn main:app --reload

check:
curl -X POST http://localhost:8000/saveEventsToFile

