
from fastapi import APIRouter
from app.services.scheduler import book_appointment

router = APIRouter(prefix="/appointments", tags=["appointments"])

@router.post("/book")
def book(data: dict):
    return book_appointment(data)
