from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="JARVIS Backend")

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"status": "JARVIS is online"}

@app.post("/chat")
def chat(request: ChatRequest):
    return {
        "reply": "JARVIS received your message: " + request.message
    }
