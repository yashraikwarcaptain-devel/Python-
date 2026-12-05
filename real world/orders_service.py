from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd

app = FastAPI()

# Simulated messy database/CSV records coming from an external vendor
RAW_ORDERS = [
    {"order_id": 101, "category": "electronics", "price": "15000", "qty": 1, "status": "completed"},
    {"order_id": 102, "category": "Electronics ", "price": 5000, "qty": 2, "status": "completed"},
    {"order_id": 102, "category": "Electronics ", "price": 5000, "qty": 2, "status": "completed"},
    {"order_id": 103, "category": "clothing", "price": None, "qty": 3, "status": "completed"},
    {"order_id": 104, "category": "clothing", "price": 1200, "qty": 1, "status": "cancelled"},
    {"order_id": 105, "category": "books", "price": 450, "qty": -1, "status": "completed"},
]

class OrderIn(BaseModel):
    order_id: int
    category: str
    price: float
    qty: int
    status: str = "completed"


@app.post("/orders")
def add_order(order: OrderIn):
    # Buggy check: ignores duplicate order_ids and negative quantities
    RAW_ORDERS.append(order.dict())
    return {"message": "Order added", "total_orders": len(RAW_ORDERS)}


@app.get("/revenue-report")
def get_revenue_report():
    df = pd.DataFrame(RAW_ORDERS)

    # 1. Calculate row total
    df["total"] = df["price"] * df["qty"]

    # 2. Group by category and sum revenue
    summary = df.groupby("category")["total"].sum()

    return summary.to_dict()