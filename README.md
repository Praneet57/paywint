# Expense entry API

A FastAPI service for recording individual expenses in SQLite. Each request supplies a name, an integer amount and a category.

## Run locally

Create and activate a Python virtual environment. From the project root, install the dependencies and start the API.

```sh
python -m pip install fastapi uvicorn sqlalchemy email-validator
python -m uvicorn main:app --reload
```

The [entry point](main.py) creates tables on startup. The [database configuration](database.py) points to a local `expense.db` file. Use a disposable working copy for test entries.

## Create an expense

Open [Swagger UI](http://127.0.0.1:8000/docs), expand `POST /expense/` and try this request body.

```json
{
  "name": "Bus ticket",
  "amount": 40,
  "category": "Travel"
}
```

The [Pydantic schema](schemas.py) defines the input fields. The [expense router](Router/expense.py) adds the record to the SQLAlchemy session, commits it and returns the submitted data. Use [GET /](http://127.0.0.1:8000/) for a quick connectivity check.
