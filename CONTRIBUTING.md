# Contributing to CampusSphere

## Reproduce a booking problem

Open an issue with the steps, expected result and actual result. For
time-related problems include the local clock, timezone, slot start and
end, and whether you used the manual form or AI booking. Use synthetic
accounts and resource IDs. Remove tokens, receipts and student details.

## Check a backend change

Use Python 3.12 and an isolated environment. From the repository root:

```sh
cd backend
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell instead: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
```

The tests use in-memory SQLite and mock model calls. No live campus
database or API key is needed. For the time conversion regression alone,
run `python -m pytest -q -k manual_booking_stores_campus_time`.

## Submit a focused change

Describe the user-visible problem, show a failing case and report what
passed after the fix. Keep test clocks fixed. If changing the shared
booking service, cover both manual and agent paths. SQLite checks alone
do not establish how concurrent transactions behave in PostgreSQL.
