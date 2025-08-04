# 🩺 AI Voice Assistant for Healthcare Appointment Booking

This project enables patients to book doctor appointments at XYZ Hospital via real-time **speech-to-speech** interaction using AI.

## 🔧 Features
- Speech-to-text transcription (Whisper)
- Natural language intent detection (GPT-4 or rule-based)
- Appointment booking via API
- Voice response (TTS)
- Secure, multilingual-ready

## 🚀 Quick Start
```bash
git clone https://github.com/your-name/speech-assistant-healthcare
cd speech-assistant-healthcare
pip install -r requirements.txt
python run_demo.py

SYSTEM ARCHITECTURE -
User (Patient via Voice)
     ↓
[1] Voice Capture & Speech-to-Text (STT) Engine
     ↓
[2] Natural Language Understanding (NLU)
     ↓
[3] Dialogue Management (Intent + Entity Handling)
     ↓
[4] Hospital Backend Integration (EHR / Scheduling)
     ↓
[5] Text-to-Speech (TTS)
     ↓
AI Voice Reply to Patient (Speech)
