# agents/retriever_agent.py

from fastapi import FastAPI
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

app = FastAPI()

# Loading embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

dimension = 384  
index = faiss.IndexFlatL2(dimension)

stored_texts = []

class AddTextRequest(BaseModel):
    texts: list

class QueryRequest(BaseModel):
    query: str
    top_k: int = 3

@app.post("/add_texts/")
def add_texts(request: AddTextRequest):
    global stored_texts

    embeddings = model.encode(request.texts)
    index.add(np.array(embeddings).astype("float32"))
    stored_texts.extend(request.texts)

    return {"message": f"{len(request.texts)} texts added to the index."}

@app.post("/query/")
def query_index(request: QueryRequest):
    query_embedding = model.encode([request.query])
    D, I = index.search(np.array(query_embedding).astype("float32"), request.top_k)

    results = [stored_texts[i] for i in I[0] if i < len(stored_texts)]
    return {
        "query": request.query,
        "top_k": request.top_k,
        "results": results
    }

