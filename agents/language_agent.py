from fastapi import FastAPI
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

app = FastAPI()

# Load PHI-2 model and tokenizer
tokenizer = AutoTokenizer.from_pretrained("microsoft/phi-2")
model = AutoModelForCausalLM.from_pretrained("microsoft/phi-2")

class LanguageRequest(BaseModel):
    user_query: str
    retrieved_chunks: list  # context

@app.post("/generate_response/")
def generate_response(request: LanguageRequest):
    context = "\n".join(request.retrieved_chunks)
    prompt = f"{context}\n\nUser question: {request.user_query}\nAnswer:"

    inputs = tokenizer(prompt, return_tensors="pt")
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=150,
            do_sample=True,
            temperature=0.7,
            top_k=50,
            top_p=0.95
        )

    answer = tokenizer.decode(outputs[0], skip_special_tokens=True)
    # Clean result
    answer = answer.split("Answer:")[-1].strip()
    return {"response": answer}

