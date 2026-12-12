# Activity 2 - Inventory and Stock Management
# Data is stored in inventory.csv (no database).
# Run:  uvicorn main:app --reload --port 8001

import csv
import os
import threading
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, HTTPException, Query, Response
from pydantic import BaseModel, Field, field_validator

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "inventory.csv")
COUNTER_FILE = os.path.join(BASE_DIR, "product_counter.txt")

FIELDS = ["product_id", "product_name", "category", "unit_price", "quantity", "reorder_level"]

lock = threading.Lock()


# ---------- csv helpers ----------

def create_csv_if_missing():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()


def to_record(row):
    return {
        "product_id": int(row["product_id"]),
        "product_name": row["product_name"],
        "category": row["category"],
        "unit_price": float(row["unit_price"]),
        "quantity": int(row["quantity"]),
        "reorder_level": int(row["reorder_level"]),
    }


def price_to_text(price):
    # keep the csv tidy: 800 instead of 800.0, 2199.5 -> 2199.50
    if price == int(price):
        return str(int(price))
    return f"{price:.2f}"


def read_all():
    create_csv_if_missing()
    with open(CSV_FILE, "r", newline="") as f:
        return [to_record(row) for row in csv.DictReader(f)]


def save_all(records):
    tmp_file = CSV_FILE + ".tmp"
    with open(tmp_file, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for r in records:
            writer.writerow({**r, "unit_price": price_to_text(r["unit_price"])})
    os.replace(tmp_file, CSV_FILE)


def get_next_id(records):
    last_id = 200
    if os.path.exists(COUNTER_FILE):
        with open(COUNTER_FILE) as f:
            text = f.read().strip()
            if text:
                last_id = int(text)
    for r in records:
        last_id = max(last_id, r["product_id"])
    return last_id + 1


def save_counter(value):
    with open(COUNTER_FILE, "w") as f:
        f.write(str(value))


def find_index(records, product_id):
    for i, r in enumerate(records):
        if r["product_id"] == product_id:
            return i
    raise HTTPException(status_code=404, detail=f"Product {product_id} not found")


def check_name_unique(records, name, skip_id=None):
    for r in records:
        if r["product_id"] != skip_id and r["product_name"].lower() == name.lower():
            raise HTTPException(status_code=409, detail=f"Product '{name}' already exists")


def is_low_stock(p):
    return p["quantity"] <= p["reorder_level"]


def with_low_stock_flag(p):
    return {**p, "low_stock": is_low_stock(p)}


# ---------- request models ----------

def check_text(v, field):
    if v is None:
        return v
    if not v.strip():
        raise ValueError(f"{field} cannot be empty")
    return v.strip()


def check_price(v):
    if v is not None and round(v, 2) != v:
        raise ValueError("unit_price can have at most 2 decimal places")
    return v


class ProductIn(BaseModel):
    # used for both POST and PUT - all fields required
    product_name: str
    category: str
    unit_price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    reorder_level: int = Field(ge=0)

    @field_validator("product_name")
    @classmethod
    def name_ok(cls, v):
        return check_text(v, "product_name")

    @field_validator("category")
    @classmethod
    def category_ok(cls, v):
        return check_text(v, "category")

    @field_validator("unit_price")
    @classmethod
    def price_ok(cls, v):
        return check_price(v)

    model_config = {
        "json_schema_extra": {
            "example": {"product_name": "Webcam", "category": "Accessories",
                        "unit_price": 2200, "quantity": 10, "reorder_level": 3}
        }
    }


class ProductPatch(BaseModel):
    product_name: Optional[str] = None
    category: Optional[str] = None
    unit_price: Optional[float] = Field(default=None, gt=0)
    quantity: Optional[int] = Field(default=None, ge=0)
    reorder_level: Optional[int] = Field(default=None, ge=0)

    @field_validator("product_name")
    @classmethod
    def name_ok(cls, v):
        return check_text(v, "product_name")

    @field_validator("category")
    @classmethod
    def category_ok(cls, v):
        return check_text(v, "category")

    @field_validator("unit_price")
    @classmethod
    def price_ok(cls, v):
        return check_price(v)

    model_config = {"json_schema_extra": {"example": {"unit_price": 2400, "reorder_level": 4}}}


class StockChange(BaseModel):
    quantity: int = Field(gt=0, description="must be a positive whole number")

    model_config = {"json_schema_extra": {"example": {"quantity": 3}}}


# ---------- app ----------

@asynccontextmanager
async def lifespan(app):
    create_csv_if_missing()
    yield


app = FastAPI(title="Inventory API", lifespan=lifespan)


@app.get("/products")
def list_products(
    category: Optional[str] = None,
    low_stock: Optional[bool] = Query(None, description="true = only low stock, false = only not low stock"),
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
):
    results = read_all()

    if category:
        results = [p for p in results if p["category"].lower() == category.lower()]
    if low_stock is not None:
        results = [p for p in results if is_low_stock(p) == low_stock]

    start = (page - 1) * size
    return [with_low_stock_flag(p) for p in results[start:start + size]]


@app.get("/products/{product_id}")
def get_product(product_id: int):
    records = read_all()
    return with_low_stock_flag(records[find_index(records, product_id)])


@app.post("/products", status_code=201)
def create_product(data: ProductIn):
    with lock:
        records = read_all()
        check_name_unique(records, data.product_name)

        new_id = get_next_id(records)
        new = {"product_id": new_id, **data.model_dump()}
        records.append(new)
        save_all(records)
        save_counter(new_id)
    return with_low_stock_flag(new)


@app.put("/products/{product_id}")
def replace_product(product_id: int, data: ProductIn):
    with lock:
        records = read_all()
        idx = find_index(records, product_id)
        check_name_unique(records, data.product_name, skip_id=product_id)

        new = {"product_id": product_id, **data.model_dump()}
        records[idx] = new
        save_all(records)
    return with_low_stock_flag(new)


@app.patch("/products/{product_id}")
def update_product(product_id: int, data: ProductPatch):
    changes = {k: v for k, v in data.model_dump(exclude_unset=True).items() if v is not None}

    with lock:
        records = read_all()
        idx = find_index(records, product_id)
        if "product_name" in changes:
            check_name_unique(records, changes["product_name"], skip_id=product_id)

        records[idx] = {**records[idx], **changes}
        save_all(records)
        updated = records[idx]
    return with_low_stock_flag(updated)


@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int):
    with lock:
        records = read_all()
        idx = find_index(records, product_id)
        if records[idx]["quantity"] > 0:
            raise HTTPException(
                status_code=409,
                detail=f"Cannot delete - {records[idx]['quantity']} units still in stock",
            )
        records.pop(idx)
        save_all(records)
    return Response(status_code=204)


@app.post("/products/{product_id}/sell")
def sell_product(product_id: int, data: StockChange):
    with lock:
        records = read_all()
        idx = find_index(records, product_id)
        product = records[idx]

        if data.quantity > product["quantity"]:
            # nothing is written in this case
            raise HTTPException(
                status_code=409,
                detail=f"Not enough stock. Requested {data.quantity}, available {product['quantity']}",
            )

        product["quantity"] -= data.quantity
        save_all(records)

    return {
        "product_id": product_id,
        "sold_quantity": data.quantity,
        "remaining_quantity": product["quantity"],
        "total_amount": round(data.quantity * product["unit_price"], 2),
    }


@app.post("/products/{product_id}/restock")
def restock_product(product_id: int, data: StockChange):
    with lock:
        records = read_all()
        idx = find_index(records, product_id)
        records[idx]["quantity"] += data.quantity  # add to stock, don't replace it
        save_all(records)
        new_qty = records[idx]["quantity"]

    return {"product_id": product_id, "added_quantity": data.quantity, "new_quantity": new_qty}
