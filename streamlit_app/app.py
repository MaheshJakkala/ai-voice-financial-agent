# streamlit_app/app.py

import streamlit as st
import requests
import os
from io import BytesIO

st.set_page_config(page_title="Finance Voice Assistant", layout="centered")

st.title("Voice-Powered Market Assistant")
st.write("Speak a query like: *'What’s our risk exposure in Asia tech today?'*")

# Upload audio file
audio_file = st.file_uploader("Upload your voice (WAV format preferred)", type=["wav", "mp3"])

if audio_file:
    st.audio(audio_file, format="audio/wav")

    # Send to orchestrator
    if st.button("Ask Voice Assistant"):
        with st.spinner("Thinking..."):
            files = {"audio": (audio_file.name, audio_file, audio_file.type)}
            response = requests.post("http://localhost:8000/ask_voice/", files=files)

            if response.status_code == 200:
                data = response.json()
                st.success("Response received!")

                st.markdown(f"** Transcription:** `{data['query']}`")
                st.markdown(f"** Answer:** {data['answer']}")

                # Play TTS audio
                audio_path = data["audio_file"]
                full_audio_path = os.path.join("agents", audio_path.lstrip("/"))  # adjust if needed

                if os.path.exists(full_audio_path):
                    with open(full_audio_path, "rb") as f:
                        st.audio(f.read(), format="audio/mp3")
                else:
                    st.warning("Audio file not found!")

            else:
                st.error(" Failed to get response from the voice assistant.")

