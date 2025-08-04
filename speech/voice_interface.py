# --- speech/voice_interface.py ---

import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import uuid
import os

def record_audio(duration=5, samplerate=44100):
    print("🎙️ Recording... Speak now.")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1)
    sd.wait()
    filename = f"temp_{uuid.uuid4()}.wav"
    wav.write(filename, samplerate, np.int16(audio * 32767))
    print("✅ Recorded.")
    return filename
