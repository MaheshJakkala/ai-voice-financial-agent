# AI Tool Usage Log

## 1. Whisper (faster-whisper)
Used for Speech-to-Text (STT) to transcribe user voice input into text.

## 2. Sentence-Transformers + FAISS
Used to encode and retrieve top-k relevant information chunks from scraped or indexed financial data.

## 3. YFinance
Used as a scraping agent to get real-time stock prices, earnings, and market news headlines.

## 4. Local LLM - Microsoft Phi-2 (or tiny-gpt2 fallback)
Used to summarize retrieved chunks and answer questions in natural language.

## 5. Pyttsx3 (TTS)
Used to convert the LLM’s answer into audible speech.

## 6. Orchestration (FastAPI)
Each AI model or tool is run as an independent microservice, connected by an orchestrator.

## 7. Streamlit
Frontend used to upload voice, display response, and play audio — all integrated in one UI.

## Model Note:
The system is designed to work entirely offline after one-time downloads, making it fully free and open-source.

