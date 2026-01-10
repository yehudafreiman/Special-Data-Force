from fastapi import FastAPI
import services.external_api_service

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

