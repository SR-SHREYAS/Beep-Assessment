
from pathlib import Path

from fastapi import FastAPI

from jobfeed.feed import load, search


app = FastAPI(
    title="Beep Job Feed API",
    description="Search and filter job opportunities.",
    version="1.0.0"
)

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

jobs = load(DATA_PATH)


@app.get("/")
def root():
    return {
        "message": "Beep Job Feed API",
        "docs": "/docs"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True
):
    return search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )
