# --- run_demo.py ---
from speech.voice_interface import record_audio
from speech.stt import transcribe_audio
from speech.tts import speak
from nlu.intent_handler import extract_intent
from app.booking import send_booking_request

if __name__ == "__main__":
    audio_path = record_audio()
    text = transcribe_audio(audio_path)
    print(f"📝 You said: {text}")

    intent = extract_intent(text)
    print(f"🤖 Intent: {intent}")

    if intent['intent'] == 'book_appointment':
        result = send_booking_request(intent['doctor'], intent['day'], "John Doe")
        response = f"Appointment booked with {intent['doctor']} on {intent['day']}."
    else:
        response = "Sorry, I couldn't understand that."

    print(f"💬 Bot: {response}")
    speak(response)

    import os
    os.remove(audio_path)































# import sounddevice as sd
# import numpy as np
# import scipy.io.wavfile as wav
# import uuid
# import os

# from speech.stt import transcribe_audio
# from speech.tts import speak_text
# from nlu.intent_handler import extract_intent

# def record_audio(filename, duration=5, samplerate=44100):
#     print("🎙️ Recording... Speak now.")
#     audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1)
#     sd.wait()
#     wav.write(filename, samplerate, np.int16(audio * 32767))
#     print("✅ Recording saved.")

# if __name__ == "__main__":
#     temp_filename = f"temp_{uuid.uuid4()}.wav"
#     record_audio(temp_filename)

#     text = transcribe_audio(temp_filename)
#     print(f"📝 Transcribed: {text}")

#     intent = extract_intent(text)
#     print(f"🤖 Intent Detected: {intent}")

#     if intent["intent"] == "book_appointment":
#         response = f"Booking an appointment with {intent['doctor']} on {intent['day']}."
#     else:
#         response = "Sorry, I didn't understand that."

#     print(f"💬 Response: {response}")
#     speak_text(response)

#     os.remove(temp_filename)
