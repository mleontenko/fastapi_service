import logging
from fastapi import FastAPI

app = FastAPI()
logging.basicConfig(filename="logs/app.log", level=logging.INFO)

@app.get("/ping")
def ping():
    logging.info("Ping endpoint hit")
    return {"message": "pong"}