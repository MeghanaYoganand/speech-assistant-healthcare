# app/frontend/gradio_app.py

import gradio as gr
import tempfile
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from speech.stt import transcribe_audio
from speech.tts import speak
from nlu.intent_handler import extract_intent
from app.booking import send_booking_request

def handle_audio(audio):
    if isinstance(audio, str):
        audio_path = audio  # if file path from mic recording
    else:
        # if it's a file-like object from upload
        audio_path = "temp.wav"
        with open(audio_path, "wb") as f:
            f.write(audio.read())

    text = transcribe_audio(audio_path)

    # with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
    #     f.write(audio.read())
    #     path = f.name

    # text = transcribe_audio(path)
    intent = extract_intent(text)

    if intent['intent'] == 'book_appointment':
        result = send_booking_request(intent['doctor'], intent['day'], "John Doe")
        response = f"Appointment booked with {intent['doctor']} on {intent['day']}."
    else:
        response = "Sorry, I couldn't understand your request."

    speak(response)
    return text, response

demo = gr.Interface(
    fn=handle_audio,
    inputs=gr.Audio(type="filepath", label="🎙 Speak to book an appointment at XYZ Hospital"),
    outputs=[
        gr.Textbox(label="📝 Transcription"),
        gr.Textbox(label="📅 Booking Response")
    ],
    title="🩺 AI Doctor Appointment Assistant",
    description="Speak naturally to book appointments with doctors at XYZ Hospital.",
    theme="soft",
    allow_flagging="never",
)

if __name__ == "__main__":
    demo.launch()





# import gradio as gr
# import sys
# import os

# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# from speech.stt import transcribe_audio
# from speech.tts import speak
# from nlu.intent_handler import extract_intent
# from app.booking import send_booking_request


# def handle_audio(audio):
#     path = audio  # Audio is already a file path from gr.Audio(type="filepath")

#     # STT
#     text = transcribe_audio(path)

#     # Intent Detection
#     intent = extract_intent(text)
#     if intent['intent'] == 'book_appointment':
#         result = send_booking_request(intent['doctor'], intent['day'], "John Doe")
#         response = f"Appointment booked with {intent['doctor']} on {intent['day']}."
#     else:
#         response = "Sorry, I couldn't understand your request."

#     # Voice Reply
#     speak(response)
#     return text, response


# # Define Gradio Interface
# demo = gr.Interface(
#     fn=handle_audio,
#     inputs=gr.Audio(type="filepath", label="🎙 Speak to book an appointment at XYZ Hospital"),
#     outputs=[
#         gr.Textbox(label="📝 Transcription"),
#         gr.Textbox(label="📅 Booking Response")
#     ],
#     title="🩺 AI Doctor Appointment Assistant",
#     description="Speak naturally to book appointments with doctors at XYZ Hospital.",
#     theme="soft",
#     allow_flagging="never"
# )


# if __name__ == "__main__":
#     demo.launch()
