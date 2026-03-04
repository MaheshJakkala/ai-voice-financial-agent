# agents/api_agent.py

import yfinance as yf
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class StockRequest(BaseModel):
    ticker: str

@app.post("/get_stock_info/")
def get_stock_info(request: StockRequest):
    try:
        ticker_data = yf.Ticker(request.ticker)
        info = ticker_data.info

        response = {
            "symbol": request.ticker.upper(),
            "current_price": info.get("currentPrice"),
            "previous_close": info.get("previousClose"),
            "market_cap": info.get("marketCap"),
            "sector": info.get("sector"),
            "earnings_surprise": info.get("earningsQuarterlyGrowth"),
        }
        return {"status": "success", "data": response}
    
    except Exception as e:
        return {"status": "error", "message": str(e)}

