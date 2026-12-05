"""Experiment 02: serve the mood model behind a FastAPI endpoint.

Run:  uvicorn main:app --reload   (from this folder)
Test: curl -X POST localhost:8000/mood -H "Content-Type: application/json" -d '{"text": "I love this"}'
"""

import time

from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

MODEL = "j-hartmann/emotion-english-distilroberta-base"

app = FastAPI(title="Mood API")
# Load the model one time, at startup, not on each request.
classifier = pipeline("text-classification", model=MODEL, top_k=3)


class MoodRequest(BaseModel):
    text: str


@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL}


@app.post("/mood")
def mood(req: MoodRequest):
    start = time.perf_counter()
    results = classifier(req.text)[0]
    latency_ms = (time.perf_counter() - start) * 1000
    return {
        "text": req.text,
        "moods": [{"label": r["label"], "score": round(r["score"], 3)} for r in results],
        "latency_ms": round(latency_ms, 1),
    }
