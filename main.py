from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Reels Maker server is working!"}

@app.get("/health")
def health():
    return {"status": "ok"}
