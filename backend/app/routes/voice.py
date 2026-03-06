
from fastapi import APIRouter
from app.services.agent import process_voice

router = APIRouter(prefix="/voice", tags=["voice"])

@router.post("/process")
async def process(data: dict):
    text = data.get("text")
    return process_voice(text)
