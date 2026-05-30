from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI(title="Local AI Agent Service")

class Query(BaseModel):
    prompt: str

OLLAMA_URL = "http://localhost:11434/api/generate"

@app.post("/ask")
def ask(query: Query):
    payload = {
        "model": "qwen2.5:1.5b",
        "prompt": query.prompt,
        "stream": False
    }
    try:
        resp = requests.post(OLLAMA_URL, json=payload, timeout=30)
        if resp.status_code == 200:
            return {"answer": resp.json()["response"]}
        else:
            return {"error": f"Ollama error: {resp.status_code} - {resp.text}"}
    except Exception as e:
        return {"error": str(e)}
