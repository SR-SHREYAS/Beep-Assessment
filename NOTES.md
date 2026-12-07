# Implementation Notes
- City alias lookup was case-sensitive; normalized input before lookup.
- Experience parsing returned the last number instead of the minimum.
- Duplicate detection was case-sensitive; standardized company, title and city keys.
- Added city and role search, fresher filtering and newest-first sorting.
- Exposed the search functionality through a FastAPI endpoint.
- API test collection initially failed due to a missing httpx2 dependency; installed it.
- Discarded case-sensitive matching and incorrect experience parsing.
- All 20 tests pass; original tests and dataset remain unchanged.
- Limitations: static JSON dataset, no pagination or persistent storage.