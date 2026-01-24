from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import yfinance as yf

app = FastAPI()
stocks_db: dict[str, float] = {"AAPL": 150.0, "GOOGL": 2800.0, "AMZN": 3400.0}

class PurchasePayload(BaseModel):
    item_id: int
    item_name: str
    quantity: Optional[int] = 1
    value: float

# Basic route to check if the server is running
@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Hello, World!"}

@app.get("/stocks/{item_id}")
def get_stock(item_id: str):
    if item_id in stocks_db:
        return {"item_id": item_id, "quantity": stocks_db[item_id]}
    else:
        raise HTTPException(status_code=404, detail="Item not found")

#Route to handle stock purchases
@app.post("/stocks/{item_id}/{quantity}")
def purchase_stock(item_id, quantity: int):
    if quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be greater than zero")

    if item_id not in stocks_db:
        raise HTTPException(status_code=404, detail="Item not found")
    else:
        stocks_db[item_id] += quantity

    return {"message": f"Purchased {quantity} of {item_id}"}