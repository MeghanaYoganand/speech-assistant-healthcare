# --- app/main.py ---
from fastapi import FastAPI, HTTPException
from app import hospital_routes
from pydantic import BaseModel

app = FastAPI()

app.include_router(hospital_routes, prefix="/api")

appointments = []

class AppointmentRequest(BaseModel):
    doctor: str
    day: str
    patient_name: str

@app.post("/book")
def book_appointment(req: AppointmentRequest):
    booking = {
        "doctor": req.doctor,
        "day": req.day,
        "patient": req.patient_name
    }
    appointments.append(booking)
    return {"message": "Appointment booked", "details": booking}
