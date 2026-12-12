# FastAPI Homework - Enrollment API & Inventory API

Two separate FastAPI apps that store their data in CSV files (no database).

| Folder | App | CSV file |
|---|---|---|
| `activity_1/` | Course Enrollment Management | `enrollments.csv` |
| `activity_2/` | Inventory and Stock Management | `inventory.csv` |

## Setup

Python 3.10+ is needed.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Running

Run each app from its own folder.

```bash
cd activity_1
uvicorn main:app --reload               # http://127.0.0.1:8000/docs
```

```bash
cd activity_2
uvicorn main:app --reload --port 8001   # http://127.0.0.1:8001/docs
```

Activity 2 uses port 8001, so both apps can run at the same time.

## Running the tests

```bash
cd activity_1 && pytest -v
cd ../activity_2 && pytest -v
```

The tests copy the sample data into a temp folder, so the real CSV files are not changed.

## Activity 1 - Endpoints

| Method | URL | What it does | Codes |
|---|---|---|---|
| GET | `/enrollments` | List all. Filters: `course`, `status`, `search` (name contains), all combined with AND. Also `page`, `size` | 200 |
| GET | `/enrollments/{id}` | Get one | 200, 404 |
| POST | `/enrollments` | Create (status is always set to Active) | 201, 400, 409, 422 |
| PUT | `/enrollments/{id}` | Replace all fields (all 5 required) | 200, 400, 404, 409, 422 |
| PATCH | `/enrollments/{id}` | Change only the fields sent | 200, 400, 404, 409, 422 |
| DELETE | `/enrollments/{id}` | Delete the row | 204, 404 |

Rules:
- Course has to be Python (12000), Playwright (15000) or FastAPI (10000).
- `fee_paid` has to be between 0 and the course fee. If PATCH changes the course, the fee is checked against the new course.
- Email has to be valid and unique (case-insensitive). A duplicate gives 409.
- Status can be `Completed` only when the full fee is paid. Otherwise you get 400.
- A `Cancelled` enrollment can't go back to Active or Completed. Trying gives 409.

Example:
```bash
curl -X POST http://127.0.0.1:8000/enrollments \
  -H "Content-Type: application/json" \
  -d '{"student_name":"Divya","email":"divya@example.com","course":"FastAPI","fee_paid":5000}'

curl "http://127.0.0.1:8000/enrollments?course=FastAPI&status=Active"
```

## Activity 2 - Endpoints

| Method | URL | What it does | Codes |
|---|---|---|---|
| GET | `/products` | List all. Filters: `category` (case-insensitive), `low_stock=true/false`. Also `page`, `size` | 200 |
| GET | `/products/{id}` | Get one | 200, 404 |
| POST | `/products` | Create | 201, 409, 422 |
| PUT | `/products/{id}` | Replace all fields (all 5 required) | 200, 404, 409, 422 |
| PATCH | `/products/{id}` | Change only the fields sent | 200, 404, 409, 422 |
| DELETE | `/products/{id}` | Delete. Allowed only when quantity is 0 | 204, 404, 409 |
| POST | `/products/{id}/sell` | `{"quantity": 3}` takes stock away | 200, 404, 409, 422 |
| POST | `/products/{id}/restock` | `{"quantity": 10}` adds to stock | 200, 404, 422 |

Rules:
- `product_name` is unique (case-insensitive). Name and category can't be empty.
- `unit_price` > 0 with at most 2 decimals. `quantity` and `reorder_level` are 0 or more.
- Low stock means `quantity <= reorder_level`. Each product in a response has a `low_stock` true/false field.
- A sale bigger than the current stock gives 409, and the CSV is not touched.
- Restock adds to the current quantity. It doesn't replace it.

Example:
```bash
curl -X POST http://127.0.0.1:8001/products/201/sell \
  -H "Content-Type: application/json" -d '{"quantity":3}'

curl "http://127.0.0.1:8001/products?low_stock=true"
```

## CSV design decisions

- **Reading and writing.** Both use Python's `csv.DictReader` and `csv.DictWriter` with a fixed header order. Values come out of the CSV as strings, so they get converted to int/float in `to_record()` before any calculation or response.
- **Header always present.** If the CSV file is missing at startup, it gets created with just the header. Every write rewrites the header, so the file keeps its header even when all rows are deleted.
- **No appending.** Every change (create, update, delete, sell, restock) reads all rows, changes the list in memory, and writes the whole file again. That avoids the extra-header problem, and also avoids a row ending up on the same line as the last one when the file has no newline at the end.
- **Safe writes.** Data goes to `<name>.csv.tmp` first, and then `os.replace()` swaps it in. `os.replace` is atomic, so a crash mid-write leaves the old file in place instead of a half-written one.
- **Validation before saving.** All checks (Pydantic plus the business rules) run before `save_all()`, so a failed request never changes the file.
- **IDs.** IDs are numbers, continuing from the sample data (104, 105, ... and 204, 205, ...). The last ID handed out is stored in `enrollment_counter.txt` / `product_counter.txt`. The next ID is `max(counter, highest id in csv) + 1`, so IDs of deleted rows are never reused, even after a restart. If the counter file is deleted, it starts again from the highest ID left in the CSV.

## Known limitation of CSV storage

**Concurrent writes.** Each change is read the whole file → change it → write the whole file. If two requests do this at the same time, one can overwrite the other's change (a lost update). It could also give the same new ID to two records.

What I did here: every write endpoint runs inside a `threading.Lock`, so within one uvicorn process only one request changes the file at a time. That doesn't help when there are several processes (`uvicorn --workers 4`) or several servers, since they don't share the lock.

What I'd do in production:
- Move to a real database (PostgreSQL, or SQLite for small apps). It handles transactions, row locking and unique constraints (unique email or product name, auto-increment IDs).
- Or, if it has to stay CSV for some reason: use a file lock (`fcntl.flock` / the `filelock` package) so separate processes also wait for each other.

Rewriting the whole file on every change also gets slow once the file is large. A database solves that too.

## Project structure

```
activity_1/
  main.py
  enrollments.csv
  test_enrollments.py
activity_2/
  main.py
  inventory.csv
  test_inventory.py
requirements.txt
README.md
screenshots/
```

## Screenshots

Swagger (`/docs`) screenshots of successful and failed requests are in the `screenshots/` folder.
The file name tells you the test case and the status code that came back.

| Activity 1 | Activity 2 |
|---|---|
| `a1_01_list_all` | `a2_01_list_all` |
| `a1_02_create_valid_201` | `a2_02_low_stock_true` |
| `a1_03_filter_fastapi_active` | `a2_03_create_valid_201` |
| `a1_04_duplicate_email_409` | `a2_04_duplicate_name_409` |
| `a1_05_fee_above_course_fee_400` | `a2_05_negative_quantity_422` |
| `a1_06_completed_without_full_fee_400` | `a2_06_sell_3_200` |
| `a1_07_put_replace_200` | `a2_07_sell_above_stock_409` |
| `a1_08_patch_fee_only_200` | `a2_08_stock_unchanged_after_failed_sale` |
| `a1_09_reactivate_cancelled_409` | `a2_09_restock_10_200` |
| `a1_10_delete_204` | `a2_10_put_replace_200` |
| `a1_11_get_deleted_404` | `a2_11_patch_price_only_200` |
| `a1_12_invalid_body_422` | `a2_12_delete_with_stock_409` |
| `a1_13_after_restart_list` (server restarted, changes still there) | `a2_13_delete_when_zero_204` |
| | `a2_14_unknown_id_404` |
| | `a2_15_invalid_body_422` |
| | `a2_16_after_restart_list` (server restarted, changes still there) |
