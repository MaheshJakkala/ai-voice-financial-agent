# orchestrator/main.py

from fastapi import FastAPI, UploadFile, File
import requests

app = FastAPI()

# URLs of microservices (running locally)
STT_URL = "http://localhost:8001/stt/"
RETRIEVE_URL = "http://localhost:8002/query/"
LLM_URL = "http://localhost:8003/generate_response/"
TTS_URL = "http://localhost:8004/tts/"

@app.post("/ask_voice/")
def ask_voice(audio: UploadFile = File(...)):
    # Step 1: Transcribe
    files = {"audio": (audio.filename, audio.file, audio.content_type)}
    stt_response = requests.post(STT_URL, files=files).json()
    query_text = stt_response.get("transcription")

    # Step 2: Retrieve chunks
    retrieval_input = {"query": query_text, "top_k": 3}
    retrieval_response = requests.post(RETRIEVE_URL, json=retrieval_input).json()
    retrieved_chunks = retrieval_response.get("results", [])

    # Step 3: Generate language response
    llm_input = {
        "user_query": query_text,
        "retrieved_chunks": retrieved_chunks
    }
    llm_response = requests.post(LLM_URL, json=llm_input).json()
    generated_text = llm_response.get("response")

    # Step 4: Convert to speech
    tts_response = requests.post(TTS_URL, params={"text": generated_text}).json()
    audio_file_path = tts_response.get("audio_file")

    return {
        "query": query_text,
        "answer": generated_text,
        "audio_file": audio_file_path
    }

