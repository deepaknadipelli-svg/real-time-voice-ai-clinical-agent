
from datetime import datetime

appointments = []

def check_availability(doctor):
    return ["10:00 AM", "11:30 AM", "3:00 PM"]

def book_appointment(data):
    doctor = data.get("doctor")
    time = data.get("time")

    if any(a["time"] == time for a in appointments):
        return {"error": "Slot already booked"}

    if datetime.now().strftime("%H:%M") > time:
        return {"error": "Cannot book past time"}

    appointment = {"doctor": doctor, "time": time}
    appointments.append(appointment)

    return {"success": True, "appointment": appointment}
