from fastapi import FastAPI, UploadFile, File
from faster_whisper import WhisperModel
import pyttsx3
import os
import uuid

app = FastAPI()

# Loading faster-whisper model
model = WhisperModel("base", device="cpu", compute_type="int8")

# Init TTS(text to speech)
tts_engine = pyttsx3.init()
tts_engine.setProperty("rate", 160)  # speed
tts_engine.setProperty("volume", 0.9)

OUTPUT_DIR = "voice_outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

@app.post("/stt/")
def speech_to_text(audio: UploadFile = File(...)):
    temp_audio = f"temp_{uuid.uuid4()}.wav"
    with open(temp_audio, "wb") as f:
        f.write(audio.file.read())

    segments, _ = model.transcribe(temp_audio)
    full_text = "".join([segment.text for segment in segments])

    os.remove(temp_audio)
    return {"transcription": full_text.strip()}

@app.post("/tts/")
def text_to_speech(text: str):
    file_name = f"{uuid.uuid4()}.mp3"
    output_path = os.path.join(OUTPUT_DIR, file_name)

    tts_engine.save_to_file(text, output_path)
    tts_engine.runAndWait()

    return {"audio_file": f"/{OUTPUT_DIR}/{file_name}"}

