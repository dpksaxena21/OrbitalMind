from fastapi import FastAPI

app = FastAPI(
    title="OrbitalMind API",
    description="The AI Operating System for Earth",
    version="0.1.0"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to OrbitalMind",
        "status": "operational"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }