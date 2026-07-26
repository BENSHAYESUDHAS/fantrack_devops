from fastapi import FastAPI
from app.routes import api, health   # ✅ FIXED

app = FastAPI(title="FanTrack F1 API")

app.include_router(api.router, prefix="/api")
app.include_router(health.router)

@app.get("/")
def root():
    return {"message": "Welcome to FanTrack F1 API"}