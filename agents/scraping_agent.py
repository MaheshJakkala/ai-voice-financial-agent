# agents/scraping_agent.py

from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os
from dotenv import load_dotenv

app = FastAPI()
load_dotenv()  # Load environment variables from .env

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

class CompanyRequest(BaseModel):
    company: str

@app.post("/get_news/")
def get_news(request: CompanyRequest):
    url = (
        f"https://newsapi.org/v2/everything?"
        f"q={request.company}&sortBy=publishedAt&pageSize=5&language=en&apiKey={NEWS_API_KEY}"
    )

    response = requests.get(url)
    data = response.json()

    headlines = [article["title"] for article in data.get("articles", [])]

    return {"company": request.company, "headlines": headlines}

