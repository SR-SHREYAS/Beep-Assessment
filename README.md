# Beep Job Feed API

Backend implementation for the Beep Engineering hiring assessment. A lightweight Python REST API for searching and filtering fictional job listings.

## Features

- Case-insensitive, alias-aware city normalization.
- Minimum experience extraction and fresher eligibility filtering.
- Duplicate removal based on company, title and city.
- Combined city and role search.
- Newest-first sorting.
- Interactive Swagger documentation.
- 20 automated tests covering feed processing, search and API behavior.

## Tech Stack

Python, FastAPI, Uvicorn and Pytest.

## Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn jobfeed.api:app --reload
```

API: http://localhost:8000

Swagger UI: http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Health check |
| GET | `/jobs` | Fresher job feed |
| GET | `/jobs?city=Pune` | Filter by city |
| GET | `/jobs?q=analyst` | Search by role |
| GET | `/jobs?city=Pune&q=analyst` | Combined search |
| GET | `/jobs?fresher_only=false` | Include experienced roles |

### Query Parameters

| Parameter | Type | Default |
|---|---|---|
| `city` | string | None |
| `q` | string | None |
| `fresher_only` | boolean | true |

### Example Request

```bash
curl "http://localhost:8000/jobs?city=Pune&q=analyst"
```

Returns a JSON array of matching job records. Unmatched queries return an empty array.

## Project Structure

```text
Beep/
├── data/
│   └── jobs.json
├── jobfeed/
│   ├── __init__.py
│   ├── feed.py
│   └── api.py
├── tests/
│   ├── test_feed.py
│   ├── test_search.py
│   └── test_api.py
├── requirements.txt
├── requirements-dev.txt
├── ISSUE.md
├── NOTES.md
└── README.md
```

## Testing

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

Result: 20 passed, including all three original assessment tests.

## Design Decisions

The supplied JSON dataset is loaded into memory at application startup. Feed processing and search logic remain independent of the HTTP layer. Duplicate detection preserves the first encountered record.

No database or external service is required.

## Limitations

The API uses a static fictional dataset and does not implement pagination, authentication or persistent storage.