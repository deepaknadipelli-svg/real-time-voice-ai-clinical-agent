from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import voice, appointments

app = FastAPI(title="Voice AI Clinical Agent")

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(voice.router)
app.include_router(appointments.router)

@app.get("/")
def root():
    return {"status": "Voice AI Agent Running"}