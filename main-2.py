from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ReelRequest(BaseModel):
    topic: str

@app.get("/")
def home():
    return {"message": "AI Reels Maker server is working!"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/create-reel")
def create_reel(request: ReelRequest):
    return {"message": f"टॉपिक मिला: {request.topic}. वीडियो बनाने का फीचर अभी तैयार नहीं है।"}
