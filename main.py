import logging
from pythonjsonlogger import jsonlogger
from fastapi import FastAPI
import os

# Ensure logs directory exists
os.makedirs("logs", exist_ok=True)

# Set up logger
log_file = "logs/app.log"
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# File handler
file_handler = logging.FileHandler(log_file)
formatter = jsonlogger.JsonFormatter(
    fmt='%(asctime)s %(levelname)s %(name)s %(message)s'
)
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

# FastAPI app
app = FastAPI()

@app.get("/ping")
def ping():
    logger.info("Ping endpoint hit", extra={"endpoint": "/ping", "status": "ok"})
    return {"message": "pong"}