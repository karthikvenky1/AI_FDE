import csv

import pytest
from fastapi.testclient import TestClient

import main

SAMPLE = """enrollment_id,student_name,email,course,fee_paid,status
101,Arun,arun@example.com,Python,12000,Active
102,Meena,meena@example.com,Playwright,15000,Active
103,Ravi,ravi@example.com,FastAPI,10000,Completed
"""


@pytest.fixture
def client(tmp_path, monkeypatch):
    # point the app at a temp csv so the real file isn't touched
    csv_path = tmp_path / "enrollments.csv"
    csv_path.write_text(SAMPLE)
    monkeypatch.setattr(main, "CSV_FILE", str(csv_path))
    monkeypatch.setattr(main, "COUNTER_FILE", str(tmp_path / "counter.txt"))
    with TestClient(main.app) as c:
        yield c


def csv_rows():
    with open(main.CSV_FILE, newline="") as f:
        return list(csv.DictReader(f))


def test_list_all(client):
    res = client.get("/enrollments")
    assert res.status_code == 200
    assert len(res.json()) == 3
    assert res.json()[0]["fee_paid"] == 12000  # converted to int


def test_filter_active_fastapi(client):
    client.post("/enrollments", json={"student_name": "Divya", "email": "divya@example.com",
                                      "course": "FastAPI", "fee_paid": 5000})
    res = client.get("/enrollments", params={"course": "FastAPI", "status": "Active"})
    names = [r["student_name"] for r in res.json()]
    assert names == ["Divya"]


def test_search_by_name(client):
    res = client.get("/enrollments", params={"search": "EEN"})
    assert [r["student_name"] for r in res.json()] == ["Meena"]


def test_create_valid(client):
    res = client.post("/enrollments", json={"student_name": "Divya", "email": "divya@example.com",
                                            "course": "FastAPI", "fee_paid": 5000})
    assert res.status_code == 201
    body = res.json()
    assert body["enrollment_id"] == 104
    assert body["status"] == "Active"
    assert csv_rows()[-1]["student_name"] == "Divya"


def test_duplicate_email(client):
    res = client.post("/enrollments", json={"student_name": "X", "email": "ARUN@example.com",
                                            "course": "Python", "fee_paid": 100})
    assert res.status_code == 409


def test_fee_more_than_course_fee(client):
    res = client.post("/enrollments", json={"student_name": "X", "email": "x@example.com",
                                            "course": "FastAPI", "fee_paid": 10001})
    assert res.status_code == 400
    assert len(csv_rows()) == 3


def test_completed_without_full_fee(client):
    res = client.patch("/enrollments/101", json={"fee_paid": 5000, "status": "Completed"})
    assert res.status_code == 400
    assert csv_rows()[0]["fee_paid"] == "12000"  # nothing saved


def test_put_replaces_all(client):
    new = {"student_name": "Arun K", "email": "arunk@example.com", "course": "FastAPI",
           "fee_paid": 10000, "status": "Completed"}
    res = client.put("/enrollments/101", json=new)
    assert res.status_code == 200
    assert res.json() == {"enrollment_id": 101, **new}
    assert csv_rows()[0]["course"] == "FastAPI"


def test_put_missing_field(client):
    res = client.put("/enrollments/101", json={"student_name": "Arun"})
    assert res.status_code == 422


def test_patch_only_fee(client):
    before = client.get("/enrollments/102").json()
    res = client.patch("/enrollments/102", json={"fee_paid": 9000})
    assert res.status_code == 200
    assert res.json() == {**before, "fee_paid": 9000}


def test_patch_course_checks_new_fee(client):
    # Meena paid 15000 for Playwright; FastAPI only costs 10000
    res = client.patch("/enrollments/102", json={"course": "FastAPI"})
    assert res.status_code == 400


def test_cancelled_cannot_be_reactivated(client):
    client.patch("/enrollments/101", json={"status": "Cancelled"})
    res = client.patch("/enrollments/101", json={"status": "Active"})
    assert res.status_code == 409
    assert csv_rows()[0]["status"] == "Cancelled"


def test_delete(client):
    assert client.delete("/enrollments/103").status_code == 204
    assert client.get("/enrollments/103").status_code == 404
    assert len(csv_rows()) == 2


def test_id_not_reused_after_delete(client):
    first = client.post("/enrollments", json={"student_name": "A", "email": "a@example.com",
                                              "course": "Python", "fee_paid": 0}).json()
    client.delete(f"/enrollments/{first['enrollment_id']}")
    second = client.post("/enrollments", json={"student_name": "B", "email": "b@example.com",
                                               "course": "Python", "fee_paid": 0}).json()
    assert second["enrollment_id"] == first["enrollment_id"] + 1


def test_header_kept_when_empty(client):
    for i in (101, 102, 103):
        client.delete(f"/enrollments/{i}")
    with open(main.CSV_FILE) as f:
        assert f.read().strip() == ",".join(main.FIELDS)


def test_unknown_id(client):
    assert client.get("/enrollments/999").status_code == 404
    assert client.put("/enrollments/999", json={"student_name": "A", "email": "a@example.com",
                                                "course": "Python", "fee_paid": 0,
                                                "status": "Active"}).status_code == 404
    assert client.patch("/enrollments/999", json={"fee_paid": 1}).status_code == 404
    assert client.delete("/enrollments/999").status_code == 404


def test_invalid_body(client):
    bad = [
        {"student_name": "", "email": "a@example.com", "course": "Python", "fee_paid": 0},
        {"student_name": "A", "email": "not-an-email", "course": "Python", "fee_paid": 0},
        {"student_name": "A", "email": "a@example.com", "course": "Java", "fee_paid": 0},
        {"student_name": "A", "email": "a@example.com", "course": "Python", "fee_paid": -5},
    ]
    for body in bad:
        assert client.post("/enrollments", json=body).status_code == 422
