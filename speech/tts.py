# --- speech/tts.py ---
import pyttsx3

engine = pyttsx3.init()

def speak(text):
    import pyttsx3
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


# def speak_text(text: str):
#     engine.say(text)
#     engine.runAndWait()
