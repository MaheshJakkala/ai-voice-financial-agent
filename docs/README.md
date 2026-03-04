#  Finance Voice Assistant (Multi-Agent System)

An open-source, fully offline voice-based market briefing assistant built with FastAPI microservices, RAG pipelines, and local LLMs (LLaMA3 via Ollama).

##  Use Case

> "What’s our risk exposure in Asia tech stocks today? Any earnings surprises?"

 Upload your voice and get a spoken response summarizing:
- Asia tech allocation (% of AUM)
- Earnings surprises (like TSMC, Samsung)
- Sentiment analysis

---

##  Architecture

```plaintext
User → STT (Whisper) → Retriever (FAISS) → Language Agent (LLaMA3 via Ollama) → TTS (pyttsx3) → Response

