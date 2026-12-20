
from fastapi import FastAPI

app = FastAPI(
    title="AI-Assisted Peer Review Platform",
    description="REST API for the language learning platform",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "name": "AI-Assisted Peer Review Platform",
        "version": "0.1.0",
        "status": "running"
    }


@app.get("/api/v1/health")
def health_check():
    return {"status": "healthy"}
