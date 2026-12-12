# Activity 1 - Course Enrollment Management
# Data is stored in enrollments.csv (no database).
# Run:  uvicorn main:app --reload

import csv
import os
import threading
from contextlib import asynccontextmanager
from typing import Literal, Optional

from fastapi import FastAPI, HTTPException, Query, Response
from pydantic import BaseModel, EmailStr, Field, field_validator

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "enrollments.csv")
COUNTER_FILE = os.path.join(BASE_DIR, "enrollment_counter.txt")

FIELDS = ["enrollment_id", "student_name", "email", "course", "fee_paid", "status"]

COURSE_FEES = {"Python": 12000, "Playwright": 15000, "FastAPI": 10000}

# only one request should rewrite the csv at a time
lock = threading.Lock()


# ---------- csv helpers ----------

def create_csv_if_missing():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()


def to_record(row):
    # everything in the csv is a string, so convert before returning
    return {
        "enrollment_id": int(row["enrollment_id"]),
        "student_name": row["student_name"],
        "email": row["email"],
        "course": row["course"],
        "fee_paid": int(row["fee_paid"]),
        "status": row["status"],
    }


def read_all():
    create_csv_if_missing()
    with open(CSV_FILE, "r", newline="") as f:
        return [to_record(row) for row in csv.DictReader(f)]


def save_all(records):
    # write to a temp file first, then swap it in.
    # if something fails midway the original file is untouched
    tmp_file = CSV_FILE + ".tmp"
    with open(tmp_file, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)
    os.replace(tmp_file, CSV_FILE)


def get_next_id(records):
    # counter file remembers the last id handed out, so ids of deleted
    # rows are never given again (even after a restart)
    last_id = 100
    if os.path.exists(COUNTER_FILE):
        with open(COUNTER_FILE) as f:
            text = f.read().strip()
            if text:
                last_id = int(text)
    # in case someone added rows to the csv by hand
    for r in records:
        last_id = max(last_id, r["enrollment_id"])
    return last_id + 1


def save_counter(value):
    with open(COUNTER_FILE, "w") as f:
        f.write(str(value))


def find_index(records, enrollment_id):
    for i, r in enumerate(records):
        if r["enrollment_id"] == enrollment_id:
            return i
    raise HTTPException(status_code=404, detail=f"Enrollment {enrollment_id} not found")


# ---------- request models ----------

Course = Literal["Python", "Playwright", "FastAPI"]
Status = Literal["Active", "Completed", "Cancelled"]


class EnrollmentCreate(BaseModel):
    student_name: str
    email: EmailStr
    course: Course
    fee_paid: int = Field(ge=0)

    @field_validator("student_name")
    @classmethod
    def name_not_empty(cls, v):
        if not v.strip():
            raise ValueError("student_name cannot be empty")
        return v.strip()

    model_config = {
        "json_schema_extra": {
            "example": {"student_name": "Divya", "email": "divya@example.com",
                        "course": "FastAPI", "fee_paid": 5000}
        }
    }


class EnrollmentUpdate(EnrollmentCreate):
    # PUT - every field is required, including status
    status: Status

    model_config = {
        "json_schema_extra": {
            "example": {"student_name": "Divya R", "email": "divya@example.com",
                        "course": "FastAPI", "fee_paid": 10000, "status": "Completed"}
        }
    }


class EnrollmentPatch(BaseModel):
    # PATCH - send only what you want to change
    student_name: Optional[str] = None
    email: Optional[EmailStr] = None
    course: Optional[Course] = None
    fee_paid: Optional[int] = Field(default=None, ge=0)
    status: Optional[Status] = None

    @field_validator("student_name")
    @classmethod
    def name_not_empty(cls, v):
        if v is not None and not v.strip():
            raise ValueError("student_name cannot be empty")
        return v.strip() if v else v

    model_config = {
        "json_schema_extra": {"example": {"fee_paid": 10000, "status": "Completed"}}
    }


# ---------- business rules ----------

def check_email_unique(records, email, skip_id=None):
    for r in records:
        if r["enrollment_id"] != skip_id and r["email"].lower() == email.lower():
            raise HTTPException(status_code=409, detail=f"Email {email} is already enrolled")


def check_rules(new, old=None):
    """new = the record as it would look after the change, old = current record (None for create)"""
    course_fee = COURSE_FEES[new["course"]]

    if new["fee_paid"] > course_fee:
        raise HTTPException(
            status_code=400,
            detail=f"fee_paid ({new['fee_paid']}) cannot be more than the {new['course']} fee ({course_fee})",
        )

    if old and old["status"] == "Cancelled" and new["status"] != "Cancelled":
        raise HTTPException(
            status_code=409,
            detail="Enrollment is Cancelled and cannot be changed back to Active or Completed",
        )

    if new["status"] == "Completed" and new["fee_paid"] != course_fee:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot mark as Completed - full fee of {course_fee} not paid (paid {new['fee_paid']})",
        )


# ---------- app ----------

@asynccontextmanager
async def lifespan(app):
    create_csv_if_missing()
    yield


app = FastAPI(title="Course Enrollment API", lifespan=lifespan)


@app.get("/enrollments")
def list_enrollments(
    course: Optional[str] = None,
    status: Optional[str] = None,
    search: Optional[str] = Query(None, description="part of the student name"),
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
):
    results = read_all()

    if course:
        results = [r for r in results if r["course"].lower() == course.lower()]
    if status:
        results = [r for r in results if r["status"].lower() == status.lower()]
    if search:
        results = [r for r in results if search.lower() in r["student_name"].lower()]

    start = (page - 1) * size
    return results[start:start + size]


@app.get("/enrollments/{enrollment_id}")
def get_enrollment(enrollment_id: int):
    records = read_all()
    return records[find_index(records, enrollment_id)]


@app.post("/enrollments", status_code=201)
def create_enrollment(data: EnrollmentCreate):
    with lock:
        records = read_all()
        check_email_unique(records, data.email)

        new = data.model_dump()
        new["status"] = "Active"  # new enrollments always start as Active
        check_rules(new)

        new_id = get_next_id(records)
        new = {"enrollment_id": new_id, **new}
        records.append(new)
        save_all(records)
        save_counter(new_id)
    return new


@app.put("/enrollments/{enrollment_id}")
def replace_enrollment(enrollment_id: int, data: EnrollmentUpdate):
    with lock:
        records = read_all()
        idx = find_index(records, enrollment_id)
        old = records[idx]

        new = {"enrollment_id": enrollment_id, **data.model_dump()}
        check_email_unique(records, new["email"], skip_id=enrollment_id)
        check_rules(new, old)

        records[idx] = new
        save_all(records)
    return new


@app.patch("/enrollments/{enrollment_id}")
def update_enrollment(enrollment_id: int, data: EnrollmentPatch):
    changes = data.model_dump(exclude_unset=True)
    # sending "course": null etc. shouldn't wipe the field
    changes = {k: v for k, v in changes.items() if v is not None}

    with lock:
        records = read_all()
        idx = find_index(records, enrollment_id)
        old = records[idx]

        new = {**old, **changes}
        if "email" in changes:
            check_email_unique(records, new["email"], skip_id=enrollment_id)
        # if course changed, fee_paid (old or new) gets checked against the new course fee here
        check_rules(new, old)

        records[idx] = new
        save_all(records)
    return new


@app.delete("/enrollments/{enrollment_id}", status_code=204)
def delete_enrollment(enrollment_id: int):
    with lock:
        records = read_all()
        idx = find_index(records, enrollment_id)
        records.pop(idx)
        save_all(records)
    return Response(status_code=204)
