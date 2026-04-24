from fastapi import FastAPI
import json
import os

app = FastAPI(title="Wired Articles API")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, "data", "wired_articles.json")


@app.get("/")
def root():
    return {"message": "API is running"}


@app.get("/articles")
def get_articles():
    if not os.path.exists(DATA_FILE):
        return {"error": "Data file not found"}

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    return {
        "total": len(data),
        "articles": data
    }