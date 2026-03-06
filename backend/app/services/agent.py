
from app.services.scheduler import check_availability

def process_voice(text):
    if "book" in text.lower():
        slots = check_availability("Dr. Sharma")
        return {"response": f"Available slots are {slots}"}
    return {"response": "Sorry, I didn't understand."}
