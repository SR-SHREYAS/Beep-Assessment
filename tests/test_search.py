
from jobfeed.feed import load, search, is_fresher


jobs = load()


def test_default_fresher_feed():
    results = search(jobs)
    assert results
    assert all(is_fresher(job) for job in results)


def test_city_filter():
    results = search(jobs, city="pUnE")
    assert results
    assert all(job["city"] == "Pune" for job in results)


def test_city_alias():
    assert search(jobs, city="Bangalore") == search(
        jobs, city="Bengaluru"
    )


def test_role_filter():
    results = search(jobs, role_contains="ANALYST")
    assert results
    assert all("analyst" in job["title"].lower() for job in results)


def test_combined_filters():
    results = search(jobs, city="Pune", role_contains="analyst")
    assert results
    assert all(
        job["city"] == "Pune"
        and "analyst" in job["title"].lower()
        and is_fresher(job)
        for job in results
    )


def test_include_experienced_jobs():
    results = search(jobs, fresher_only=False)
    assert len(results) > len(search(jobs))
    assert any(not is_fresher(job) for job in results)


def test_no_matches():
    assert search(jobs, city="nonexistent") == []


def test_empty_input():
    assert search([]) == []


def test_newest_first():
    dates = [job["posted_on"] for job in search(jobs)]
    assert dates == sorted(dates, reverse=True)


def test_no_input_mutation():
    from copy import deepcopy

    original = deepcopy(jobs)
    search(jobs)
    assert jobs == original
