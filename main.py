from fastapi import FastAPI
from fastapi.responses import JSONResponse
import os

app = FastAPI(title="Dogfood FastAPI", version="1.0.0")

@app.get("/")
def root():
    return {"status": "ok", "service": "dogfood-fastapi-0426", "framework": "FastAPI"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/api/items")
def list_items():
    return {"items": ["item1", "item2", "item3"]}
