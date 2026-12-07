
from fastapi.testclient import TestClient

from jobfeed.api import app
from jobfeed.feed import is_fresher


client = TestClient(app)


def test_root():
    assert client.get("/").status_code == 200


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_default_jobs():
    response = client.get("/jobs")
    assert response.status_code == 200
    assert response.json()
    assert all(is_fresher(job) for job in response.json())


def test_job_search():
    response = client.get(
        "/jobs",
        params={"city": "Pune", "q": "analyst"}
    )
    assert response.status_code == 200

    results = response.json()
    assert results
    assert all(
        job["city"] == "Pune"
        and "analyst" in job["title"].lower()
        for job in results
    )


def test_no_results():
    response = client.get("/jobs", params={"city": "nonexistent"})
    assert response.status_code == 200
    assert response.json() == []


def test_invalid_boolean():
    response = client.get(
        "/jobs", params={"fresher_only": "invalid"}
    )
    assert response.status_code == 422


def test_all_experience_levels():
    response = client.get(
        "/jobs", params={"fresher_only": "false"}
    )
    assert response.status_code == 200
    assert any(not is_fresher(job) for job in response.json())
