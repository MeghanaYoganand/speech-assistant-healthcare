# --- speech/stt.py ---
# --- Updated speech/stt.py ---
import whisper
import os
import uuid
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav

def record_audio(filename=None, duration=5, samplerate=44100):
    if not filename:
        filename = f"temp_{uuid.uuid4()}.wav"
    print("🎙️ Recording... Speak now.")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1)
    sd.wait()
    wav.write(filename, samplerate, np.int16(audio * 32767))
    print("✅ Recorded.")
    return filename

model = whisper.load_model("base")

def transcribe_audio(audio_path):
    print("🔍 Transcribing audio with translation...")
    result = model.transcribe(audio_path, task="translate")  # This auto-translates to English
    return result["text"]


# def transcribe_audio(audio_path: str) -> str:
#     result = model.transcribe(audio_path)
#     return result["text"]