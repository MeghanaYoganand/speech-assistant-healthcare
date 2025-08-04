# --- app/booking.py ---
import requests

def send_booking_request(doctor: str, day: str, patient: str):
    url = "http://localhost:8000/book"
    payload = {"doctor": doctor, "day": day, "patient_name": patient}
    response = requests.post(url, json=payload)
    return response.json()