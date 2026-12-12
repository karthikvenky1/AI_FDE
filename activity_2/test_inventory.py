import csv

import pytest
from fastapi.testclient import TestClient

import main

SAMPLE = """product_id,product_name,category,unit_price,quantity,reorder_level
201,Keyboard,Accessories,800,15,5
202,Mouse,Accessories,450,4,5
203,Monitor,Displays,9500,8,2
"""

WEBCAM = {"product_name": "Webcam", "category": "Accessories",
          "unit_price": 2200, "quantity": 10, "reorder_level": 3}


@pytest.fixture
def client(tmp_path, monkeypatch):
    csv_path = tmp_path / "inventory.csv"
    csv_path.write_text(SAMPLE)
    monkeypatch.setattr(main, "CSV_FILE", str(csv_path))
    monkeypatch.setattr(main, "COUNTER_FILE", str(tmp_path / "counter.txt"))
    with TestClient(main.app) as c:
        yield c


def csv_row(product_id):
    with open(main.CSV_FILE, newline="") as f:
        for row in csv.DictReader(f):
            if row["product_id"] == str(product_id):
                return row
    return None


def test_list_all(client):
    res = client.get("/products")
    assert res.status_code == 200
    assert len(res.json()) == 3


def test_low_stock_filter(client):
    low = client.get("/products", params={"low_stock": "true"}).json()
    assert [p["product_name"] for p in low] == ["Mouse"]
    not_low = client.get("/products", params={"low_stock": "false"}).json()
    assert [p["product_name"] for p in not_low] == ["Keyboard", "Monitor"]


def test_category_filter_case_insensitive(client):
    res = client.get("/products", params={"category": "displays"}).json()
    assert [p["product_name"] for p in res] == ["Monitor"]


def test_create_valid(client):
    res = client.post("/products", json=WEBCAM)
    assert res.status_code == 201
    assert res.json()["product_id"] == 204
    assert csv_row(204)["product_name"] == "Webcam"


def test_duplicate_name(client):
    res = client.post("/products", json={**WEBCAM, "product_name": "keyboard"})
    assert res.status_code == 409


def test_negative_quantity(client):
    res = client.post("/products", json={**WEBCAM, "quantity": -1})
    assert res.status_code == 422


def test_bad_price(client):
    assert client.post("/products", json={**WEBCAM, "unit_price": 0}).status_code == 422
    assert client.post("/products", json={**WEBCAM, "unit_price": 10.555}).status_code == 422
    assert client.post("/products", json={**WEBCAM, "unit_price": 10.55}).status_code == 201


def test_sell(client):
    res = client.post("/products/201/sell", json={"quantity": 3})
    assert res.status_code == 200
    assert res.json() == {"product_id": 201, "sold_quantity": 3,
                          "remaining_quantity": 12, "total_amount": 2400}
    assert csv_row(201)["quantity"] == "12"


def test_sell_more_than_stock(client):
    res = client.post("/products/202/sell", json={"quantity": 5})
    assert res.status_code == 409
    assert csv_row(202)["quantity"] == "4"


def test_sell_zero(client):
    assert client.post("/products/201/sell", json={"quantity": 0}).status_code == 422


def test_restock(client):
    res = client.post("/products/202/restock", json={"quantity": 10})
    assert res.status_code == 200
    assert res.json() == {"product_id": 202, "added_quantity": 10, "new_quantity": 14}
    assert csv_row(202)["quantity"] == "14"


def test_put_replaces(client):
    new = {"product_name": "Mech Keyboard", "category": "Accessories",
           "unit_price": 3500, "quantity": 6, "reorder_level": 2}
    res = client.put("/products/201", json=new)
    assert res.status_code == 200
    assert csv_row(201)["product_name"] == "Mech Keyboard"


def test_put_missing_field(client):
    assert client.put("/products/201", json={"product_name": "X"}).status_code == 422


def test_patch_only_price(client):
    before = client.get("/products/203").json()
    res = client.patch("/products/203", json={"unit_price": 9999.99})
    assert res.status_code == 200
    assert res.json() == {**before, "unit_price": 9999.99}
    assert csv_row(203)["unit_price"] == "9999.99"


def test_delete_with_stock(client):
    res = client.delete("/products/201")
    assert res.status_code == 409
    assert csv_row(201) is not None


def test_delete_when_empty(client):
    client.post("/products/202/sell", json={"quantity": 4})
    assert client.delete("/products/202").status_code == 204
    assert client.get("/products/202").status_code == 404


def test_unknown_id(client):
    assert client.get("/products/999").status_code == 404
    assert client.patch("/products/999", json={"quantity": 1}).status_code == 404
    assert client.delete("/products/999").status_code == 404
    assert client.post("/products/999/sell", json={"quantity": 1}).status_code == 404
    assert client.post("/products/999/restock", json={"quantity": 1}).status_code == 404
