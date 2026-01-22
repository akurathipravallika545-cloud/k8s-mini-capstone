from fastapi import FastAPI
import os

app = FastAPI()

APP_NAME = os.getenv("APP_NAME", "k8s-mini")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def root():
    return {
        "service": APP_NAME,
        "status": "running"
    }
