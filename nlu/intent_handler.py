# --- nlu/intent_handler.py ---
import re

def extract_intent(text):      # (text: str) -> dict:
    text = text.lower()
    if "book" in text and "appointment" in text:
        doctor = re.search(r"dr\.?\s?\w+", text)
        day = re.search(r"monday|tuesday|wednesday|thursday|friday", text)
        return {
            "intent": "book_appointment",
            "doctor": doctor.group(0) if doctor else None,
            "day": day.group(0).capitalize() if day else None
        }
    return {"intent": "unknown"}

    # if "appointment" in text and ("book" in text or "schedule" in text):
    #     doctor_match = re.search(r"(dr\.?\s?\w+)", text)
    #     date_match = re.search(r"(monday|tuesday|wednesday|thursday|friday)", text)
    #     return {
    #         "intent": "book_appointment",
    #         "doctor": doctor_match.group(0) if doctor_match else None,
    #         "day": date_match.group(0).capitalize() if date_match else None
    #     }
    # return {"intent": "unknown"}
