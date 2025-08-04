# app/hospital_routes.py

from fastapi import APIRouter, FastAPI, HTTPException
from pydantic import BaseModel
import json
import os

router = APIRouter()

#  Load doctors from JSON
data_path = os.path.join(os.path.dirname(__file__), "..", "data", "doctors.json")
with open(data_path) as f:
    doctors = json.load(f)


#  Appointment model
class Appointment(BaseModel):
    doctor: str
    day: str
    patient_name: str

#  Doctor availability checks
def is_available(doctor: str, day: str) -> bool:
    for d in doctors:
        if d["name"].lower() == doctor.lower():
            return day.capitalize() in d["available_days"]
    return False

def suggest_alternative(doctor: str):
    for d in doctors:
        if d["name"].lower() == doctor.lower():
            return d["available_days"]
    return None

def find_fallback(day: str):
    for d in doctors:
        if day.capitalize() in d["available_days"]:
            return d["name"]
    return None

# Routes
@router.get("/")
def read_root():
    return {"status": " Hospital API is running "}

@router.get("/doctors")
def get_doctors():
    return {"doctors": doctors}

@router.post("/book")
def book_appointment(appt: Appointment):
    if is_available(appt.doctor, appt.day):
        return {
            "message": f" Appointment booked with {appt.doctor} on {appt.day} for {appt.patient_name}."
        }

    alt_days = suggest_alternative(appt.doctor)
    if alt_days:
        return {
            "message": f" {appt.doctor} is not available on {appt.day}.",
            "suggestion": f" Available days for {appt.doctor} are: {', '.join(alt_days)}"
        }

    fallback_doctor = find_fallback(appt.day)
    if fallback_doctor:
        return {
            "message": f" Doctor '{appt.doctor}' not available or unknown.",
            "suggestion": f" But Dr. {fallback_doctor} is available on {appt.day}."
        }

    raise HTTPException(status_code=400, detail=" No doctors available on the selected day.")







# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# @app.get("/")
# def read_root():
#     return {"status": "Hospital API is running 🚀"}

# class Appointment(BaseModel):
#     doctor: str
#     day: str
#     patient_name: str

# @app.post("/book")
# def book_appointment(appt: Appointment):
#     return {
#         "message": f"Appointment booked with {appt.doctor} on {appt.day} for {appt.patient_name}."
#     }
